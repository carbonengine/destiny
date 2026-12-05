"""Offline Git-mechanics companion tests.

These do NOT execute PowerShell or Josh; they verify the same underlying
Git ref/index/merge operations using synthetic prefixed commit history.
The real-Josh/Pester suite is Import-CarbonGrpc.Tests.ps1.
"""
from __future__ import annotations

import os
import pathlib
import shutil
import subprocess
import tempfile
import unittest


def git(root: pathlib.Path, *args: str, data: str | None = None) -> str:
    r = subprocess.run(
        ['git', '-C', str(root), *args], input=data, text=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, env={**os.environ, 'GIT_TERMINAL_PROMPT': '0'},
    )
    if r.returncode != 0:
        raise AssertionError(f'git {args} failed: {r.stderr}\n{r.stdout}')
    return r.stdout.strip()


def git_result(root: pathlib.Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(['git', '-C', str(root), *args], text=True, capture_output=True)


def initialize_repo(path: pathlib.Path):
    path.mkdir(parents=True, exist_ok=True)
    git(path, 'init', '-q')
    git(path, 'config', 'user.name', 'Unit Test')
    git(path, 'config', 'user.email', 'test@example.com')


def make_commit(path, file, content, message):
    filename = path / file
    filename.parent.mkdir(parents=True, exist_ok=True)
    filename.write_text(content)
    git(path, 'add', file)
    git(path, 'commit', '-qm', message)


def prepare_history(scratch, source):
    """Simulate Josh's :prefix transformation, using git mktree/commit-tree.

    This is NOT a replacement for Josh; only tests Git integration semantics.
    """
    git(scratch, 'fetch', '--no-tags', '--', str(source), 'HEAD')
    ancestry = git(scratch, 'rev-list', '--reverse', 'FETCH_HEAD').splitlines()
    last = None
    for rev in ancestry:
        tree = git(scratch, 'rev-parse', f'{rev}^{{tree}}')
        nested = git(scratch, 'mktree', data=f'040000 tree {tree}\tcarbon-grpc\n')
        message = git(scratch, 'log', '-1', '--format=%s', rev)
        opts = ['commit-tree', nested]
        if last:
            opts += ['-p', last]
        opts += ['-m', message]
        last = git(scratch, *opts)
    git(scratch, 'update-ref', 'refs/josh/import-carbon-grpc', last)
    return last


class GitMechanicsTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='destiny josh git-fixture ')
        self.path = pathlib.Path(self.temp.name)
        self.dest = self.path / 'Destiny path with spaces'
        self.source = self.dest / 'carbon-grpc'
        initialize_repo(self.dest)
        make_commit(self.dest, 'README.md', 'destiny', 'destiny base')
        git(self.dest, 'branch', '-M', 'distributed-dev')
        initialize_repo(self.source)
        make_commit(self.source, 'README.md', 'carbon', 'carbon history 1')
        make_commit(self.source, 'src/lib.rs', 'pub fn work() {}', 'carbon history 2')
        self.original = git(self.dest, 'rev-parse', 'HEAD')
        self.source_tree = git(self.source, 'rev-parse', 'HEAD^{tree}')

    def tearDown(self):
        self.temp.cleanup()

    def stage_user_changes(self):
        (self.dest / 'README.md').write_text('destiny with changes')
        (self.dest / 'target').mkdir()
        (self.dest / 'target' / 'object.o').write_text('binary')
        git(self.dest, 'add', '-A', '--', '.', ':(exclude)target')
        self.assertIn('160000 ', git(self.dest, 'ls-files', '--stage', '--', 'carbon-grpc'))

    def prepare(self):
        scratch = self.path / 'scratch'
        git(self.path, 'clone', '--local', '--no-hardlinks', '--no-checkout', '--', str(self.dest), str(scratch))
        git(scratch, 'checkout', '--detach', self.original)
        git(scratch, 'config', 'user.name', 'Unit Test')
        git(scratch, 'config', 'user.email', 'test@example.com')
        filtered = prepare_history(scratch, self.source)
        self.assertEqual(self.source_tree, git(scratch, 'rev-parse', f'{filtered}:carbon-grpc'))
        self.assertIn('040000 tree', git(scratch, 'ls-tree', filtered, '--', 'carbon-grpc'))
        git(scratch, 'merge', '--allow-unrelated-histories', '--no-ff', '--no-edit', filtered)
        ref = 'refs/heads/migration/josh-carbon-grpc-test'
        git(self.dest, 'fetch', '--no-tags', '--', str(scratch), f'HEAD:{ref}')
        return ref, filtered

    def test_prepared_branch_leaves_staged_user_index_unchanged(self):
        self.stage_user_changes()
        status = git(self.dest, 'status', '--porcelain=v1')
        ref, _ = self.prepare()
        self.assertEqual(status, git(self.dest, 'status', '--porcelain=v1'))
        self.assertEqual(self.original, git(self.dest, 'rev-parse', 'HEAD'))
        self.assertTrue((self.source / '.git').is_dir())
        self.assertEqual('tree', git(self.dest, 'cat-file', '-t', f'{ref}:carbon-grpc'))

    def test_staged_gitlink_can_be_removed_without_deleting_source(self):
        self.stage_user_changes()
        git(self.dest, 'restore', '--staged', '--', 'carbon-grpc')
        self.assertTrue((self.source / '.git').is_dir())
        self.assertEqual('', git(self.dest, 'ls-files', '--stage', '--', 'carbon-grpc'))

    def test_checkpoint_and_import_source_history(self):
        self.stage_user_changes()
        ref, filtered = self.prepare()
        git(self.dest, 'restore', '--staged', '--', 'carbon-grpc')
        git(self.dest, 'add', '-A', '--', '.', ':(exclude)carbon-grpc', ':(exclude)target')
        self.assertEqual('', git(self.dest, 'ls-files', 'target'))
        git(self.dest, 'commit', '-qm', 'checkpoint pending')
        backup = self.path / 'source-backup'
        shutil.move(self.source, backup)
        git(self.dest, 'merge', '--no-ff', '--no-edit', ref)
        self.assertTrue((backup / '.git').is_dir())
        self.assertFalse((self.source / '.git').exists())
        self.assertTrue((self.source / 'src/lib.rs').is_file())
        self.assertEqual(self.source_tree, git(self.dest, 'rev-parse', 'HEAD:carbon-grpc'))
        self.assertEqual('', git(self.dest, 'merge-base', '--is-ancestor', self.original, 'HEAD'))
        self.assertEqual('', git(self.dest, 'merge-base', '--is-ancestor', filtered, 'HEAD'))
        self.assertIn('carbon history 2', git(self.dest, 'log', '--format=%s', '--', 'carbon-grpc/src/lib.rs'))
        self.assertTrue(git(self.dest, 'ls-files', '--stage', '--', 'carbon-grpc/src/lib.rs').startswith('100644 '))

    def test_existing_source_repo_is_not_deleted_by_prepare(self):
        self.prepare()
        self.assertTrue((self.source / '.git').exists())
        self.assertEqual('pub fn work() {}', (self.source / 'src/lib.rs').read_text())

    def test_missing_source_fetch_fails_without_changing_original_branch(self):
        missing = self.path / 'missing'
        scratch = self.path / 'scratch'
        git(self.path, 'clone', '--local', '--no-hardlinks', '--', str(self.dest), str(scratch))
        failure = git_result(scratch, 'fetch', '--no-tags', '--', str(missing), 'HEAD')
        self.assertNotEqual(failure.returncode, 0)
        self.assertEqual(self.original, git(self.dest, 'rev-parse', 'HEAD'))

    def test_local_bare_origin_only_receives_ordinary_tree(self):
        ref, _ = self.prepare()
        backup = self.path / 'backup'
        shutil.move(self.source, backup)
        git(self.dest, 'merge', '--no-ff', '--no-edit', ref)
        remote = self.path / 'origin.git'
        git(self.path, 'init', '-q', '--bare', str(remote))
        git(self.dest, 'remote', 'add', 'origin', str(remote))
        git(self.dest, 'push', '--set-upstream', 'origin', 'distributed-dev')
        self.assertEqual(git(self.dest, 'rev-parse', 'HEAD'), git(remote, 'rev-parse', 'refs/heads/distributed-dev'))
        self.assertTrue(git(remote, 'ls-tree', 'refs/heads/distributed-dev', '--', 'carbon-grpc').startswith('040000 tree '))

    def test_history_insertion_has_two_merge_parents(self):
        ref, _ = self.prepare()
        self.assertEqual(3, len(git(self.dest, 'rev-list', '--parents', '-n', '1', ref).split()))

    def test_tree_preserved_with_nested_path(self):
        ref, _ = self.prepare()
        self.assertEqual(self.source_tree, git(self.dest, 'rev-parse', f'{ref}:carbon-grpc'))
        self.assertEqual('pub fn work() {}', git(self.dest, 'show', f'{ref}:carbon-grpc/src/lib.rs'))

    def make_toolkit(self):
        toolkit = self.dest / 'tools' / 'destiny-josh-migration'
        toolkit.mkdir(parents=True, exist_ok=True)
        names = ('Import-CarbonGrpc.ps1','Test-CarbonGrpc.ps1','Import-CarbonGrpc.Tests.ps1',
                 'InstallerContract.Tests.py','GitMechanics.Tests.py','README.md','AUDIT.md','.gitignore')
        for name in names:
            (toolkit / name).write_text('v1: ' + name)
        return toolkit, [f'tools/destiny-josh-migration/{name}' for name in names]

    def publish(self, paths):
        git(self.dest, 'add', '-A', '--', *paths)
        staged = git(self.dest, 'diff', '--cached', '--name-only', '--', *paths)
        if staged:
            git(self.dest, 'commit', '--only', '-qm', 'publish pipeline', '--', *paths)
        return git(self.dest, 'rev-parse', 'HEAD')

    def test_pipeline_only_commit_preserves_staged_gitlink_and_other_changes(self):
        self.stage_user_changes()
        _, paths = self.make_toolkit()
        original_status = git(self.dest, 'diff', '--cached', '--name-only')
        rev = self.publish(paths)
        self.assertNotEqual(self.original, rev)
        committed = git(self.dest, 'diff-tree', '--no-commit-id', '--name-only', '-r', rev)
        self.assertEqual(set(paths), set(committed.splitlines()))
        self.assertEqual(original_status, git(self.dest, 'diff', '--cached', '--name-only'))
        self.assertIn('160000', git(self.dest, 'ls-files', '--stage', '--', 'carbon-grpc'))

    def test_pipeline_ignores_neighboring_private_files(self):
        toolkit, paths = self.make_toolkit()
        (toolkit / '.env').write_text('private=VALUE')
        (toolkit / 'secret.key').write_text('PRIVATE')
        (toolkit / 'old.zip').write_text('BINARY')
        self.publish(paths)
        self.assertNotIn('.env', git(self.dest, 'ls-files'))
        self.assertNotIn('secret.key', git(self.dest, 'ls-files'))
        self.assertNotIn('old.zip', git(self.dest, 'ls-files'))

    def test_repeat_toolkit_publish_is_idempotent(self):
        _, paths = self.make_toolkit()
        head = self.publish(paths)
        self.assertEqual(head, self.publish(paths))

    def test_toolkit_commit_preserves_untracked_target(self):
        _, paths = self.make_toolkit()
        (self.dest / 'target').mkdir(exist_ok=True)
        (self.dest / 'target/generated.o').write_text('artifact')
        self.publish(paths)
        self.assertEqual('',git(self.dest,'ls-files','target'))
        self.assertTrue((self.dest/'target/generated.o').is_file())

    def test_remote_non_fast_forward_rejects_without_overwrite(self):
        _, paths = self.make_toolkit()
        self.publish(paths)
        bare = self.path / 'remote.git'
        git(self.path, 'init', '-q', '--bare', str(bare))
        git(self.dest, 'remote', 'add', 'origin', str(bare))
        git(self.dest, 'push', '-u', 'origin', 'distributed-dev')
        other = self.path/'other'
        git(self.path, 'clone', '-q', str(bare), str(other))
        git(other, 'config', 'user.name', 'Other')
        git(other, 'config', 'user.email', 'other@example.org')
        git(other, 'checkout', '-q', 'distributed-dev')
        make_commit(other,'from-other','remote','remote change')
        git(other,'push','origin','distributed-dev')
        remote_tip=git(bare,'rev-parse','refs/heads/distributed-dev')
        make_commit(self.dest,'local-only','local','local change')
        push=git_result(self.dest,'push','origin','distributed-dev')
        self.assertNotEqual(0,push.returncode)
        self.assertEqual(remote_tip,git(bare,'rev-parse','refs/heads/distributed-dev'))

    def test_synthetic_source_restore_after_premerge_error(self):
        backup=self.path/'backup-source'
        shutil.move(self.source, backup)
        self.assertFalse(self.source.exists())
        shutil.move(backup,self.source)
        self.assertTrue((self.source/'.git').is_dir())
        self.assertEqual(self.original,git(self.dest,'rev-parse','HEAD'))

    def test_unrelated_staged_change_survives_toolkit_push(self):
        _,paths=self.make_toolkit()
        (self.dest/'README.md').write_text('staged change')
        git(self.dest,'add','README.md')
        remote=self.path/'bare.git'
        git(self.path,'init','-q','--bare',str(remote))
        git(self.dest,'remote','add','origin',str(remote))
        published=self.publish(paths)
        git(self.dest,'push','-u','origin','distributed-dev')
        self.assertEqual(published,git(remote,'rev-parse','refs/heads/distributed-dev'))
        self.assertEqual('destiny',git(remote,'show','refs/heads/distributed-dev:README.md'))
        self.assertEqual('README.md',git(self.dest,'diff','--cached','--name-only'))

    def test_pipeline_history_does_not_change_source_history(self):
        _,paths=self.make_toolkit()
        source_head=self.source_head if hasattr(self,'source_head') else git(self.source,'rev-parse','HEAD')
        self.publish(paths)
        self.assertEqual(source_head,git(self.source,'rev-parse','HEAD'))


if __name__ == '__main__':
    unittest.main(verbosity=2)
