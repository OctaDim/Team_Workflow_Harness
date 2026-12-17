"""Exercise the proposed Git sequence using temporary repositories and a local bare remote."""

from pathlib import Path
import os
import subprocess
from tempfile import TemporaryDirectory
import unittest


GIT_ENV = {
    **os.environ,
    "GIT_CONFIG_GLOBAL": os.devnull,
    "GIT_CONFIG_NOSYSTEM": "1",
    "GIT_AUTHOR_NAME": "Fixture",
    "GIT_AUTHOR_EMAIL": "fixture@example.invalid",
    "GIT_COMMITTER_NAME": "Fixture",
    "GIT_COMMITTER_EMAIL": "fixture@example.invalid",
}
FETCH = ("fetch", "--no-tags", "--refmap=")


class PreparationBlocked(Exception):
    pass


def git(repo, *args):
    return subprocess.run(
        ["git", *args], cwd=repo, env=GIT_ENV, check=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
    ).stdout.strip()


def has_ancestor(repo, ancestor, tip):
    try:
        git(repo, "merge-base", "--is-ancestor", ancestor, tip)
    except subprocess.CalledProcessError as error:
        if error.returncode == 1:
            return False
        raise
    return True


def tip(repo, ref):
    return git(repo, "rev-parse", "--verify", ref)


def server_tip(repo):
    fields = git(repo, "ls-remote", "--exit-code", "agreed", "refs/heads/main").split()
    if len(fields) != 2 or fields[1] != "refs/heads/main":
        raise PreparationBlocked("ambiguous server main")
    return fields[0]


def assert_clean(repo):
    if git(repo, "status", "--porcelain=v1", "--untracked-files=all"):
        raise PreparationBlocked("worktree or index has changes")


def synchronize_main(repo, after_update=lambda: None):
    local_ref = "refs/heads/main"
    for _ in range(4):
        local, remote = tip(repo, local_ref), server_tip(repo)
        if local != remote:
            git(repo, *FETCH, "agreed", "refs/heads/main")
            if tip(repo, "FETCH_HEAD") != remote:
                continue
            if not has_ancestor(repo, local, remote):
                raise PreparationBlocked("local main is ahead or diverged")
            assert_clean(repo)
            worktrees = git(repo, "worktree", "list", "--porcelain").split("\n\n")
            owners = [
                Path(block.splitlines()[0].removeprefix("worktree "))
                for block in worktrees
                if f"branch {local_ref}" in block.splitlines()
            ]
            if owners == [repo]:
                git(repo, "merge", "--ff-only", remote)
            elif not owners:
                git(repo, *FETCH, ".", f"{remote}:{local_ref}")
            else:
                raise PreparationBlocked("main is checked out in another worktree")
            after_update()
        if server_tip(repo) == tip(repo, local_ref) == remote:
            return remote
    raise PreparationBlocked("could not verify equality while the target moved")


def prepare_first_task(repo):
    main = synchronize_main(repo)
    work = tip(repo, "HEAD")
    if has_ancestor(repo, main, work):
        return work
    if not has_ancestor(repo, work, main):
        raise PreparationBlocked("agree how to integrate the working branch")
    assert_clean(repo)
    git(repo, "merge", "--ff-only", main)
    return tip(repo, "HEAD")


class GitAcceptance(unittest.TestCase):
    def create_fixture(self):
        # Each mode below is independent, including test methods that use subtests.
        folder = TemporaryDirectory(prefix="main-freshness-git-")
        self.addCleanup(folder.cleanup)
        root = Path(folder.name)
        remote, publisher, checkout = (root / name for name in ("server.git", "publisher", "checkout"))
        git(root, "init", "--bare", "--initial-branch=main", str(remote))
        git(root, "clone", str(remote), str(publisher))
        git(publisher, "commit", "--allow-empty", "-m", "Base")
        git(publisher, "push", "origin", "main")
        git(root, "clone", "--origin", "agreed", str(remote), str(checkout))
        return publisher, checkout

    def advance(self, publisher, message="Advance main"):
        git(publisher, "commit", "--allow-empty", "-m", message)
        git(publisher, "push", "origin", "main")
        return tip(publisher, "main")

    def test_create_branch_from_either_source(self):
        for source in ("remote SHA directly", "checked-out local main"):
            with self.subTest(source=source):
                publisher, repo = self.create_fixture()
                if source == "remote SHA directly":
                    git(repo, "switch", "-c", "fixture/setup")
                expected = self.advance(publisher)
                self.assertNotEqual(tip(repo, "main"), expected)
                synchronized = synchronize_main(repo)
                start = expected if source == "remote SHA directly" else tip(repo, "main")
                self.assertEqual(synchronized, start)
                git(repo, "branch", "fixture/work", start)
                self.assertEqual(tip(repo, "fixture/work"), server_tip(repo))

    def test_first_task_fast_forwards_an_untouched_branch(self):
        publisher, repo = self.create_fixture()
        git(repo, "switch", "-c", "fixture/work", synchronize_main(repo))
        current_main = self.advance(publisher)
        self.assertEqual(prepare_first_task(repo), current_main)
        self.assertEqual(tip(repo, "main"), current_main)

    def test_first_task_preserves_own_commits_when_main_is_in_history(self):
        publisher, repo = self.create_fixture()
        git(repo, "switch", "-c", "fixture/work")
        current_main = self.advance(publisher)
        git(repo, *FETCH, "agreed", "refs/heads/main")
        git(repo, "merge", "--ff-only", current_main)
        git(repo, "commit", "--allow-empty", "-m", "Own work")
        original = tip(repo, "HEAD")
        self.assertEqual(prepare_first_task(repo), original)
        self.assertEqual(tip(repo, "main"), current_main)

    def test_first_task_stops_before_merge_or_rebase(self):
        publisher, repo = self.create_fixture()
        git(repo, "switch", "-c", "fixture/work")
        git(repo, "commit", "--allow-empty", "-m", "Own work")
        original = tip(repo, "HEAD")
        current_main = self.advance(publisher)
        with self.assertRaisesRegex(PreparationBlocked, "agree how to integrate"):
            prepare_first_task(repo)
        self.assertEqual(tip(repo, "HEAD"), original)
        self.assertEqual(tip(repo, "main"), current_main)

    def test_separate_pr_preparations_and_later_follow_up_target_current_server_tip(self):
        for route in ("adopted route", "ordinary route"):
            with self.subTest(route=route):
                publisher, repo = self.create_fixture()
                git(repo, "switch", "-c", "fixture/work")
                git(repo, "commit", "--allow-empty", "-m", "PR work")
                work_tip = tip(repo, "HEAD")
                self.advance_and_sync(publisher, repo, "Before open")
                self.advance_and_sync(publisher, repo, "Before merge")
                merge_result = self.advance(publisher, "Simulated confirmed squash")
                latest = self.advance(publisher, "Unrelated later integration")
                self.assertNotEqual(merge_result, latest)
                self.assertEqual(synchronize_main(repo), latest)
                self.assertTrue(has_ancestor(repo, merge_result, tip(repo, "main")))
                self.assertEqual(tip(repo, "HEAD"), work_tip)

    def advance_and_sync(self, publisher, repo, message):
        expected = self.advance(publisher, message)
        self.assertNotEqual(expected, tip(repo, "main"))
        self.assertEqual(synchronize_main(repo), expected)

    def test_ahead_or_diverged_main_preserves_local_ref(self):
        for diverged in (False, True):
            with self.subTest(diverged=diverged):
                publisher, repo = self.create_fixture()
                git(repo, "commit", "--allow-empty", "-m", "Local main work")
                original = tip(repo, "main")
                if diverged:
                    self.advance(publisher)
                with self.assertRaisesRegex(PreparationBlocked, "ahead or diverged"):
                    synchronize_main(repo)
                self.assertEqual(tip(repo, "main"), original)

    def test_dirty_worktree_or_index_preserves_local_ref_and_files(self):
        for changes in ("tracked", "staged", "untracked"):
            with self.subTest(changes=changes):
                publisher, repo = self.create_fixture()
                tracked = repo / "tracked.txt"
                if changes == "tracked":
                    tracked.write_text("tracked baseline")
                    git(repo, "add", tracked.name)
                    git(repo, "commit", "-m", "Track fixture")
                    git(repo, "push", "agreed", "main")
                    git(publisher, "pull", "--ff-only")
                tracked.write_text("preserve this change")
                if changes == "staged":
                    git(repo, "add", tracked.name)
                status = git(repo, "status", "--porcelain=v1", "--untracked-files=all")
                original = tip(repo, "main")
                self.advance(publisher)
                with self.assertRaisesRegex(PreparationBlocked, "worktree or index"):
                    synchronize_main(repo)
                self.assertEqual(tip(repo, "main"), original)
                self.assertEqual(git(repo, "status", "--porcelain=v1", "--untracked-files=all"), status)
                self.assertEqual(tracked.read_text(), "preserve this change")

    def test_main_in_another_worktree_is_not_updated_from_this_worktree(self):
        publisher, repo = self.create_fixture()
        git(repo, "switch", "-c", "fixture/work")
        sibling = repo.parent / "main-worktree"
        git(repo, "worktree", "add", str(sibling), "main")
        original = tip(repo, "main")
        current_main = self.advance(publisher)
        with self.assertRaisesRegex(PreparationBlocked, "another worktree"):
            synchronize_main(repo)
        self.assertEqual(tip(sibling, "HEAD"), original)
        self.assertEqual(synchronize_main(sibling), current_main)

    def test_remote_moves_after_update(self):
        publisher, repo = self.create_fixture()
        git(repo, "switch", "-c", "fixture/work")
        initial = self.advance(publisher)
        follow_up = []

        def move_after_first_update():
            if not follow_up:
                self.assertEqual(tip(repo, "main"), initial)
                follow_up.append(self.advance(publisher))

        self.assertEqual(synchronize_main(repo, move_after_first_update), follow_up[0])


if __name__ == "__main__":
    unittest.main(verbosity=2)
