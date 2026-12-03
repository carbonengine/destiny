# The Carbon Linux port provides an x86-64 Release triplet.
FROM debian:trixie-slim AS runtime-deps
RUN apt-get update && apt-get install -y --no-install-recommends \
        ca-certificates libbz2-1.0 libcrypt1 libgdbm-compat4t64 libgomp1 libncursesw6 \
        libnsl2 libreadline8t64 libstdc++6 libtcl8.6 libtk8.6 zlib1g \
    && rm -rf /var/lib/apt/lists/*

FROM runtime-deps AS native-build
ARG BUILD_JOBS=4
RUN apt-get update && apt-get install -y --no-install-recommends \
        autoconf autoconf-archive automake build-essential cmake curl git \
        libbz2-dev libcrypt-dev libgdbm-compat-dev libicu76 libncurses-dev \
        libnsl-dev libreadline-dev libtirpc-dev libtool ninja-build patchelf \
        perl pkg-config python3 tk-dev unzip xz-utils zip zlib1g-dev \
    && rm -rf /var/lib/apt/lists/*
RUN curl --retry 2 --connect-timeout 10 --max-time 180 -fsSLo /tmp/powershell.tar.gz \
        https://github.com/PowerShell/PowerShell/releases/download/v7.4.22/powershell-7.4.22-linux-x64.tar.gz \
    && echo '9de443bef974f219c98a33b0f4096aace7f30b42188f37a1b14c5da7e82c8a6a  /tmp/powershell.tar.gz' | sha256sum -c - \
    && mkdir -p /opt/powershell \
    && tar -xzf /tmp/powershell.tar.gz -C /opt/powershell \
    && ln -s /opt/powershell/pwsh /usr/local/bin/pwsh \
    && rm /tmp/powershell.tar.gz

WORKDIR /src
COPY .gitmodules CMakeLists.txt CMakePresets.json LICENSE.md carbon-destinyConfig.cmake destiny.rc vcpkg.json vcpkg-configuration.json /src/
COPY cmake /src/cmake
COPY include /src/include
COPY src /src/src
COPY python /src/python
COPY tests /src/tests
COPY tools/Build-Destiny.ps1 /src/tools/Build-Destiny.ps1
COPY services/native /src/services/native

# Preserve the source repository's pinned gitlinks without adding .git to the build context.
RUN git init --quiet \
    && git update-index --add --cacheinfo 160000,6d9d7df564a1ccdaa994e4ad39ccd4a32360867b,vendor/github.com/microsoft/vcpkg \
    && git update-index --add --cacheinfo 160000,ec7d8d86e07879d1c73ba2016ac34dd6610fef6a,vendor/github.com/carbonengine/vcpkg-registry \
    && git submodule update --init --depth 1

RUN --mount=type=cache,target=/root/.cache/vcpkg/registries,sharing=locked \
    --mount=type=cache,target=/downloads,sharing=locked \
    VCPKG_DOWNLOADS=/downloads pwsh -NoLogo -NoProfile -File tools/Build-Destiny.ps1 -BuildDirectory /build/native -Jobs "$BUILD_JOBS"

COPY .github/workflows/Cargo.toml .github/workflows/binary-provenance.json /src/.github/workflows/
COPY .github/workflows/target/x86_64-unknown-linux-musl/release/ci-package /usr/local/bin/ci-package
RUN python3 -c 'import hashlib, json, pathlib, sys; file = pathlib.Path("/usr/local/bin/ci-package"); expected = json.loads(pathlib.Path(".github/workflows/binary-provenance.json").read_bytes())["executables"]["ci-package"]; sys.exit(0 if hashlib.sha256(file.read_bytes()).hexdigest() == expected else "ci-package SHA-256 mismatch")' \
    && ci-package /build/native /opt/destiny-native \
    && python3 services/native/test_driver.py /opt/destiny-native/bin/destiny-native

FROM runtime-deps AS native-runtime
COPY --from=native-build /opt/destiny-native /opt/destiny-native
RUN /opt/destiny-native/bin/destiny-native --python -c 'import destiny; park = destiny.Ballpark(); park.ConfigureFixedTicks(250); park.StepFixedTick(); assert park.currentTime == 1 and park.time == 2500000'
ENTRYPOINT ["/opt/destiny-native/bin/destiny-native"]
