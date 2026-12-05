#!/usr/bin/env python3
"""Optional operator for disposable Agones namespaces. Its wire API has no SDK dependency."""

import argparse
import hashlib
import ipaddress
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
from urllib.parse import urlsplit
import uuid


class Capability(Exception):
    pass


def identifier():
    return uuid.uuid4().hex


class Cluster:
    def __init__(self, config, work):
        self.config, self.work = config, Path(work)
        self.leases, self.points, self.previous = {}, {}, {}

    def env(self, name):
        try:
            return self.config["environments"][name]
        except KeyError:
            raise Capability(f"no disposable operator environment {name!r}") from None

    def kubectl(self, env, *args, data=None, source=None, output=subprocess.PIPE, check=True):
        namespace = self.env(env)["namespace"]
        argv = [*self.config["kubectl"], "--namespace", namespace, *args]
        result = subprocess.run(
            argv,
            input=data,
            stdin=source,
            stdout=output,
            stderr=subprocess.PIPE,
            timeout=self.config.get("command_timeout_seconds", 90),
        )
        if check and result.returncode:
            raise RuntimeError(
                f"kubectl {args[0]} failed: {result.stderr.decode(errors='replace')[-600:]}"
            )
        return result

    def get(self, env, resource, name=None):
        args = [resource] + ([name] if name else [])
        return json.loads(self.kubectl(env, "get", *args, "-o", "json").stdout)

    def patch(self, env, resource, changes):
        self.kubectl(env, "patch", resource, "--type=merge", "-p", json.dumps(changes))

    def service(self, env, role):
        names = {
            "storage": "statefulset/destiny-postgres",
            "matchmaker": "deployment/destiny-matchmaker",
            "replication": "deployment/destiny-replication",
            "fleet": "fleet/destiny-simulation",
            "autoscaler": "fleetautoscaler/destiny-simulation",
        }
        return self.env(env).get("resources", {}).get(role, names[role])

    def fleet(self, env):
        namespace = self.env(env)["namespace"]
        fleet_name = self.service(env, "fleet").split("/")[-1]
        pods = {p["metadata"]["name"]: p for p in self.get(env, "pods")["items"]}
        workers = []
        for game in self.get(env, "gameservers.agones.dev")["items"]:
            meta, status, spec = game["metadata"], game.get("status", {}), game["spec"]
            labels = meta.get("labels", {})
            name = meta["name"]
            pod = pods.get(name, {})
            container_name=spec.get("container","simulation")
            container = next(
                (
                    c
                    for c in pod.get("spec",{}).get("containers",[])
                    if c["name"] == container_name
                ),
                None,
            )
            info = pod.get("status", {})
            runtime = next((c for c in info.get("containerStatuses",[]) if c["name"]==container_name),{})
            workers.append(
                {
                    "worker": name,
                    "node": pod.get("spec", {}).get("nodeName"),
                    "environment": namespace,
                    "state": status.get("state", ""),
                    "release": container["image"] if container else None,
                    "image_id":runtime.get("imageID"),
                    "address": info.get("podIP"),
                    "system": labels.get("destiny.carbon/solar-system"),
                    "eligible": labels.get("agones.dev/fleet") == fleet_name
                    and not meta.get("deletionTimestamp")
                    and "destiny.carbon/allocation-id" not in labels,
                    "waiting": [
                        s.get("state", {}).get("waiting", {}).get("reason")
                        for s in info.get("containerStatuses", [])
                    ],
                }
            )
        endpoints = []
        for entry in self.get(env, "endpointslices.discovery.k8s.io")["items"]:
            if entry["metadata"].get("labels", {}).get(
                "kubernetes.io/service-name"
            ) in {
                self.service(env, "matchmaker").split("/")[-1],
                self.service(env, "replication").split("/")[-1],
            }:
                endpoints.extend(
                    a
                    for e in entry.get("endpoints", [])
                    if e.get("conditions", {}).get("ready")
                    for a in e["addresses"]
                )
        return {
            "environment": namespace,
            "workers": workers,
            "serving_endpoints": endpoints,
        }

    def owner(self, env, placement):
        addr = urlsplit(placement["simulationTarget"]).hostname
        workers = [
            g for g in self.fleet(env)["workers"] if addr in {g["address"], g["worker"]}
        ]
        if len(workers) != 1:
            raise AssertionError(
                f"expected one GameServer at advertised address {addr}, found {len(workers)}"
            )
        return workers[0]

    def lease(self, kind, value):
        key = identifier()
        self.leases[key] = (kind, value)
        return key

    def scale(self, env, role, count, wait=True):
        resource = self.service(env, role)
        old = self.get(env, resource)["spec"]["replicas"]
        self.kubectl(env, "scale", resource, f"--replicas={count}")
        if wait and count == 0:
            # Deployments can omit status.replicas at zero.
            self.wait(
                lambda: not self.get(env, resource).get("status", {}).get("replicas", 0)
            )
        elif wait:
            self.kubectl(env, "rollout", "status", resource, "--timeout=90s")
        return old

    def wait(self, read):
        end = time.monotonic() + float(self.config.get("wait_seconds", 90))
        while not read():
            if time.monotonic() >= end:
                raise TimeoutError("operator convergence deadline expired")
            time.sleep(0.25)

    def configuration(self, env, changes):
        actions = []
        try:
            if set(changes) <= {"floor", "ceiling", "buffer"} and changes:
                name = self.service(env, "autoscaler")
                policy = self.get(env, name)["spec"]["policy"]
                fields = {
                    "floor": "minReplicas",
                    "ceiling": "maxReplicas",
                    "buffer": "bufferSize",
                }
                new = {**policy["buffer"], **{fields[k]: v for k, v in changes.items()}}
                actions.append((env, name, {"spec": {"policy": policy}}))
                self.patch(
                    env, name, {"spec": {"policy": {"type": "Buffer", "buffer": new}}}
                )
                self.wait(
                    lambda: (
                        new["minReplicas"]
                        <= len(self.fleet(env)["workers"])
                        <= new["maxReplicas"]
                    )
                )
            elif set(changes) in ({"image"}, {"resources"}, {"restore_image"}):
                if "restore_image" in changes:
                    env = "restore"
                name = self.service(env, "fleet")
                spec = self.get(env, name)["spec"]["template"]["spec"]
                containers = spec["template"]["spec"]["containers"]

                def body(values):
                    return {
                        "spec": {
                            "template": {
                                "spec": {"template": {"spec": {"containers": values}}}
                            }
                        }
                    }

                actions.append((env, name, body(containers)))
                changed = []
                for container in containers:
                    c = dict(container)
                    if c["name"] == spec.get("container", "simulation"):
                        if "resources" in changes:
                            c["resources"] = changes["resources"]
                        else:
                            c["image"] = changes.get(
                                "image", changes.get("restore_image")
                            )
                    changed.append(c)
                self.patch(env, name, body(changed))
            else:
                raise Capability(
                    f"configure requires a deployment hook for {sorted(changes)}"
                )
        except BaseException:
            self.revert(actions)
            raise
        return self.lease("configuration", actions)

    def revert(self, actions):
        for env, name, body in reversed(actions):
            self.patch(env, name, body)

    def fault(self, env, q):
        kind = q["kind"]
        if kind=="no_ready_capacity":
            scaler=self.service(env,"autoscaler")
            fleet=self.service(env,"fleet")
            original=self.get(env,scaler)
            declaration={k:original[k] for k in ("apiVersion","kind","spec")}
            declaration["metadata"]={"name":original["metadata"]["name"]}
            desired=self.get(env,fleet)["spec"]["replicas"]
            lease=self.lease("capacity",(env,fleet,desired,declaration))
            self.kubectl(env,"delete",scaler)
            self.kubectl(env,"scale",fleet,"--replicas=0")
            self.wait(lambda:all(w["state"]!="Ready" for w in self.fleet(env)["workers"]))
            return lease
        if kind in {"owner_storage_partition","owner_partition","allocation_api"}:
            if kind=="allocation_api":
                selector=self.get(env,self.service(env,"matchmaker"))["spec"]["selector"]
                service=json.loads(self.kubectl(env,"get","--namespace=default","service/kubernetes","-o","json").stdout)
                ends=json.loads(self.kubectl(env,"get","--namespace=default","endpointslices","-l","kubernetes.io/service-name=kubernetes","-o","json").stdout)
                addresses=set(service["spec"].get("clusterIPs",[service["spec"]["clusterIP"]]))
                addresses.update(ip for item in ends["items"] for end in item.get("endpoints",[]) for ip in end["addresses"])
            else:
                w=self.owner(env,q["placement"])
                selector={"matchLabels":{"agones.dev/gameserver":w["worker"]}}
                pod=self.get(env,"pod",w["worker"])
                if pod["metadata"]["labels"].get("agones.dev/gameserver")!=w["worker"]:
                    raise Capability("configure a pod selector appropriate to this GameServer distribution")
                addresses=set()
                if kind=="owner_storage_partition":
                    database=self.get(env,"pod",self.env(env).get("database_pod","destiny-postgres-0"))
                    addresses.update(ip["ip"] for ip in database["status"]["podIPs"])
            name="acceptance-partition-"+identifier()[:10]
            spec={"podSelector":selector,"policyTypes":["Egress"],"egress":[]}
            if kind=="owner_partition": spec["policyTypes"].append("Ingress");spec["ingress"]=[]
            else:
                if not addresses: raise Capability("partition needs routable destination addresses")
                blocks=[]
                for cidr in ("0.0.0.0/0","::/0"):
                    excluded=[str(ipaddress.ip_network(ip)) for ip in addresses if
                              ipaddress.ip_address(ip).version==ipaddress.ip_network(cidr).version]
                    block={"cidr":cidr}
                    if excluded: block["except"]=excluded
                    blocks.append({"ipBlock":block})
                spec["egress"]=[{"to":blocks}]
            resource={"apiVersion":"networking.k8s.io/v1","kind":"NetworkPolicy","metadata":{"name":name},"spec":spec}
            key=self.lease("network",(env,name))
            self.kubectl(env,"create","-f","-",data=json.dumps(resource).encode())
            return key
        if kind in {"storage", "volume_unavailable", "replication"}:
            role = "replication" if kind == "replication" else "storage"
            previous = self.get(env, self.service(env, role))["spec"]["replicas"]
            handle = self.lease("scale", (env, role, previous))
            self.scale(env, role, 0)
            return handle
        if kind == "ineligible_capacity":
            # Mark a Ready server ineligible using the declared allocation selector.
            ready = [
                w
                for w in self.fleet(env)["workers"]
                if w["state"] == "Ready" and w["eligible"]
            ]
            if len(ready) < 2:
                raise Capability("selector trial needs at least two Ready GameServers")
            name = ready[0]["worker"]
            tag = identifier()
            lease = self.lease("label", (env, name, tag))
            self.kubectl(
                env,
                "label",
                "gameserver/" + name,
                "destiny.carbon/allocation-id=" + tag,
            )
            return lease
        raise Capability(f"provide an operator hook for fault {kind!r}")

    def heal(self, key):
        kind, value = self.leases[key]
        if kind == "configuration":
            self.revert(value)
        elif kind == "scale":
            self.scale(*value)
        elif kind=="network":
            env,name=value
            self.kubectl(env,"delete","networkpolicy/"+name,"--ignore-not-found")
        elif kind=="capacity":
            env,fleet,desired,declaration=value
            self.kubectl(env,"scale",fleet,f"--replicas={desired}")
            self.kubectl(env,"apply","-f","-",data=json.dumps(declaration).encode())
        elif kind == "label":
            env, name, tag = value
            labels = self.get(env, "gameserver", name)["metadata"]["labels"]
            if labels.get("destiny.carbon/allocation-id") == tag:
                self.kubectl(
                    env, "label", "gameserver/" + name, "destiny.carbon/allocation-id-"
                )
        elif kind == "deploy":
            env, path = value
            self.kubectl(env, "delete", "--ignore-not-found", "-f", path)
        del self.leases[key]

    def database(self, env, command, source=None, output=subprocess.PIPE, check=True):
        cfg = self.env(env)
        pod = cfg.get("database_pod", "destiny-postgres-0")
        return self.kubectl(
            env,
            "exec",
            "-i",
            pod,
            "-c",
            cfg.get("database_container", "postgres"),
            "--",
            *command,
            "-U",
            cfg.get("database_user", "destiny"),
            "-d",
            cfg.get("database", "destiny"),
            source=source,
            output=output,
            check=check,
        )

    def checkpoint(self, env):
        key = identifier()
        path = self.work / key
        with path.open("wb") as target:
            self.database(
                env,
                ["pg_dump", "--format=custom", "--no-owner", "--no-acl"],
                output=target,
            )
        with path.open("rb") as source:
            self.points[key] = (path, hashlib.file_digest(source,"sha256").digest())
        return key

    def load(self, env, key):
        path, approved = self.points[key]
        with path.open("rb") as source:
            if hashlib.file_digest(source,"sha256").digest() != approved:
                return {"restored": False, "error": "archive checksum mismatch"}
            source.seek(0)
            out = self.database(env,["pg_restore","--single-transaction","--exit-on-error",
                                     "--clean","--if-exists","--no-owner","--no-acl"],source=source,check=False)
        return {
            "restored": not out.returncode,
            "error": out.stderr.decode(errors="replace")[-500:]
            if out.returncode
            else "",
        }

    def hook(self, argv, request):
        result = subprocess.run(
            argv,
            input=json.dumps(request).encode() + b"\n",
            stdout=subprocess.PIPE,
            stderr=sys.stderr,
            timeout=self.config.get("command_timeout_seconds", 90),
            check=True,
        )
        return json.loads(result.stdout)

    def dispatch(self, q):
        env, op = q.get("environment", "active"), q["op"]
        self.env(env)
        hooks = self.config.get("hooks", {})
        specific = op + "." + str(q.get("kind", q.get("role", "")))
        if specific in hooks or op in hooks:
            return self.hook(hooks.get(specific, hooks.get(op)), q)
        if op == "fleet":
            return self.fleet(env)
        if op == "owner":
            return self.owner(env, q["placement"])
        if op == "allocations":
            return [
                w
                for w in self.fleet(env)["workers"]
                if w["state"] == "Allocated" and w["system"] == str(q["system"])
            ]
        if op == "configure":
            return self.configuration(env, q["changes"])
        if op == "fault":
            return self.fault(env, q)
        if op == "fault_target":
            kind, data = self.leases[q["lease"]]
            if kind == "label":
                return [data[1]]
            raise Capability("fault_target requires a deployment hook for this fault")
        if op in {"revert", "heal", "undo_deploy"}:
            return self.heal(q["lease"])
        if op == "restart":
            role = q["role"]
            if role in {"matchmaker", "replication", "storage"}:
                self.kubectl(env, "rollout", "restart", self.service(env, role))
            elif role in {"all", "stateless"}:
                roles = ["matchmaker", "replication"] + (
                    ["storage"] if role == "all" else []
                )
                for part in roles:
                    self.kubectl(env, "rollout", "restart", self.service(env, part))
                if role == "all":
                    names = ["pod/" + r["worker"] for r in self.fleet(env)["workers"]]
                    if names:
                        self.kubectl(env, "delete", *names, "--wait=false")
            elif role == "owner":
                name = self.owner(env, q["placement"])["worker"]
                self.kubectl(env, "delete", "pod/" + name, "--wait=false")
            else:
                raise Capability(f"unknown restart role {role!r}")
            return None
        if op == "checkpoint":
            return self.checkpoint(env)
        if op == "damage_copy":
            path, digest = self.points[q["point"]]
            key = identifier()
            new = self.work / key
            shutil.copyfile(path,new)
            with new.open("r+b") as output:
                offset=path.stat().st_size//2
                if q["damage"]=="truncate":
                    output.truncate(offset)
                elif q["damage"]=="bit_flip":
                    output.seek(offset)
                    changed=bytes([output.read(1)[0]^128])
                    output.seek(offset)
                    output.write(changed)
                else:
                    raise ValueError("unrecognized archive damage")
            self.points[key] = (new, digest)
            return key
        if op in {"restore_point", "discard_restore"}:
            dest = q["destination"]
            if (
                dest != "restore"
                or self.env(env)["namespace"] == self.env(dest)["namespace"]
            ):
                raise ValueError(
                    "restore requires a separately configured restore namespace"
                )
            if op == "restore_point":
                if dest not in self.previous:
                    self.previous[dest] = self.checkpoint(dest)
                return self.load(dest, q["point"])
            result = self.load(dest, self.previous[dest])
            if not result["restored"]:
                raise RuntimeError(result["error"])
            del self.previous[dest]
            return None
        if op == "deploy":
            path = self.env(env).get("manifests", {}).get(q["release"])
            if not path:
                raise Capability(f"no rendered {q['release']!r} manifests for {env!r}")
            self.kubectl(env, "apply", "--server-side", "-f", path)
            return {
                "applied": True,
                "lease": self.lease("deploy", (env, path)) if env == "blank" else None,
            }
        if op == "rollout_status":
            spec = self.get(env, self.service(env, "fleet"))["spec"]["template"]["spec"]
            wanted = next(
                c["image"]
                for c in spec["template"]["spec"]["containers"]
                if c["name"] == spec.get("container", "simulation")
            )
            workers = [
                r for r in self.fleet(env)["workers"] if r["state"] != "Allocated"
            ]
            return {
                "ready": bool(workers)
                and all(
                    w["release"] == wanted and w["state"] == "Ready" for w in workers
                ),
                "failed": any(
                    reason in {"ErrImagePull", "ImagePullBackOff", "CrashLoopBackOff"}
                    for w in workers
                    for reason in w["waiting"]
                ),
            }
        if op == "readiness":
            url = self.env(env).get("probes", {}).get(q["role"])
            if not url:
                raise Capability(
                    f"no published {q['role']!r} readiness probe configured"
                )
            try:
                with urllib.request.urlopen(url, timeout=2) as reply:
                    return {"ready": 200 <= reply.status < 300, "listening": True}
            except urllib.error.HTTPError:
                return {"ready": False, "listening": True}
            except (urllib.error.URLError, TimeoutError):
                return {"ready": False, "listening": False}
        raise Capability(f"operator needs a deployment hook for {op!r}")

    def close(self):
        for key in reversed(list(self.leases)):
            self.heal(key)
        for dest in list(self.previous):
            result = self.load(dest, self.previous[dest])
            if not result["restored"]:
                raise RuntimeError(result["error"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", default=os.environ.get("DESTINY_E2E_OPERATOR"))
    args = parser.parse_args()
    if not args.config:
        parser.error("supply --config or DESTINY_E2E_OPERATOR")
    config = json.loads(Path(args.config).read_text())
    with tempfile.TemporaryDirectory(prefix="destiny-operator-") as work:
        cluster = Cluster(config, work)
        try:
            for line in sys.stdin:
                try:
                    answer = {"result": cluster.dispatch(json.loads(line))}
                except Exception as error:
                    code = (
                        "UNSUPPORTED_CAPABILITY"
                        if isinstance(error, Capability)
                        else "OPERATOR_ERROR"
                    )
                    answer = {"error": {"code": code, "message": str(error)}}
                print(json.dumps(answer, allow_nan=False), flush=True)
        finally:
            cluster.close()


if __name__ == "__main__":
    main()
