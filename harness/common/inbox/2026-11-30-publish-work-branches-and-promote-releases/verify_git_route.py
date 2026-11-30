"""Exercise release history and fast-forward with disposable Git repositories."""

import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import unittest


class ReleaseRouteTest(unittest.TestCase):
    def setUp(self):
        scratch = TemporaryDirectory(prefix="deploy-route-git-")
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name)
        self.remote = self.root / "origin.git"
        self.repo = self.root / "publisher"
        self.repo.mkdir()
        self.git(self.root, "init", "--bare", "-b", "main", str(self.remote))
        self.git(self.repo, "init", "-b", "main")
        self.git(self.repo, "remote", "add", "origin", str(self.remote))
        self.initial = self.commit(self.repo, "initial", "Initial version")
        self.git(self.repo, "branch", "deploy")
        self.git(self.repo, "push", "origin", "main", "deploy")

    @staticmethod
    def git(repo, *args, check=True):
        env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
        env.update(
            GIT_CONFIG_NOSYSTEM="1",
            GIT_CONFIG_GLOBAL=os.devnull,
            GIT_AUTHOR_NAME="Fixture Author",
            GIT_AUTHOR_EMAIL="fixture@example.invalid",
            GIT_COMMITTER_NAME="Fixture Integrator",
            GIT_COMMITTER_EMAIL="integrator@example.invalid",
        )
        return subprocess.run(
            ("git", "-C", str(repo), *args),
            env=env, text=True, capture_output=True, check=check,
        )

    def output(self, repo, *args):
        return self.git(repo, *args).stdout.strip()

    def commit(self, repo, name, subject):
        (repo / name).write_text(f"{name}\n", encoding="utf-8")
        self.git(repo, "add", "--", name)
        self.git(repo, "commit", "-m", subject)
        return self.output(repo, "rev-parse", "HEAD")

    def head(self, repo, ref):
        return self.output(repo, "rev-parse", ref)

    def feature(self, branch, names):
        self.git(self.repo, "switch", "-c", branch, "deploy")
        commits = [self.commit(self.repo, name, f"Implement {name}") for name in names]
        self.git(self.repo, "push", "origin", f"{commits[-1]}:refs/heads/{branch}")
        self.assertEqual(self.head(self.remote, branch), commits[-1])
        return commits

    def integrate(self, branch, commits):
        before = self.head(self.repo, "deploy")
        original = {sha: self.output(self.repo, "cat-file", "commit", sha) for sha in commits}
        self.git(self.repo, "switch", "deploy")
        self.git(self.repo, "merge", "--no-ff", "-m", f"Integrate {branch}", branch)
        result = self.head(self.repo, "deploy")
        self.assertEqual(
            self.output(self.repo, "rev-list", "--parents", "-n", "1", result).split(),
            [result, before, commits[-1]],
        )
        self.git(self.repo, "push", "origin", "deploy")
        self.assertEqual(self.head(self.remote, branch), commits[-1])
        for sha in commits:
            self.git(self.remote, "merge-base", "--is-ancestor", sha, result)
            self.assertEqual(self.output(self.remote, "cat-file", "commit", sha), original[sha])
        return result

    def release_list(self, previous, deploy, main):
        self.git(self.repo, "merge-base", "--is-ancestor", previous, deploy)
        return self.output(
            self.repo, "log", "--reverse", "--topo-order",
            "--format=%H %s", f"{previous}..{deploy}", "--not", main,
        ).splitlines()

    def squash(self, deploy):
        self.git(self.repo, "switch", "main")
        base = self.head(self.repo, "main")
        self.git(self.repo, "merge", "--squash", deploy)
        self.git(self.repo, "commit", "-m", f"Release snapshot\n\nDeploy-Head: {deploy}")
        main = self.head(self.repo, "main")
        self.assertEqual(self.output(self.repo, "rev-list", f"{base}..{main}"), main)
        self.assertEqual(self.head(self.repo, f"{main}^"), base)
        self.assertEqual(self.head(self.repo, f"{main}^{{tree}}"), self.head(self.repo, f"{deploy}^{{tree}}"))
        self.git(self.repo, "push", "origin", "main")
        return main

    def test_two_releases_preserve_history_and_list_only_new_commits(self):
        first_commits = self.feature("feature/first", ("first", "second"))
        first_deploy = self.integrate("feature/first", first_commits)
        first_list = self.release_list(self.initial, first_deploy, self.initial)
        self.assertEqual(first_list, [
            f"{first_commits[0]} Implement first",
            f"{first_commits[1]} Implement second",
            f"{first_deploy} Integrate feature/first",
        ])
        first_main = self.squash(first_deploy)

        second_commits = self.feature("feature/second", ("third",))
        second_deploy = self.integrate("feature/second", second_commits)
        second_list = self.release_list(first_deploy, second_deploy, first_main)
        self.assertEqual(second_list, [
            f"{second_commits[0]} Implement third",
            f"{second_deploy} Integrate feature/second",
        ])
        self.assertFalse(set(first_list) & set(second_list))
        second_main = self.squash(second_deploy)
        self.assertEqual(self.head(self.remote, "main"), second_main)
        self.assertEqual(self.head(self.remote, "deploy"), second_deploy)
        self.assertEqual(self.output(self.repo, "rev-list", "--count", f"{self.initial}..main"), "2")
        self.assertEqual(
            self.git(self.repo, "merge-base", "--is-ancestor", second_deploy, second_main, check=False).returncode,
            1,
        )

    def test_sync_preserves_dirty_divergent_and_occupied_work(self):
        checkout = self.root / "agent"
        self.git(self.root, "clone", str(self.remote), str(checkout))
        self.git(checkout, "branch", "deploy", "origin/deploy")
        commits = self.feature("feature/sync", ("feature",))
        deploy_sha = self.integrate("feature/sync", commits)
        main_sha = self.squash(deploy_sha)
        self.git(checkout, "fetch", "origin")
        self.assertEqual(self.head(checkout, "main"), self.initial)
        dirty = checkout / "operator-notes"
        dirty.write_text("Local work\n", encoding="utf-8")
        self.assertTrue(self.output(checkout, "status", "--porcelain"))
        self.assertEqual(self.head(checkout, "main"), self.initial)
        self.assertEqual(dirty.read_text(), "Local work\n")
        dirty.unlink()
        self.git(checkout, "merge", "--ff-only", main_sha)
        self.assertEqual(self.head(checkout, "main"), main_sha)

        linked = self.root / "other-worktree"
        self.git(checkout, "worktree", "add", str(linked), "deploy")
        self.assertIn("branch refs/heads/deploy", self.output(checkout, "worktree", "list", "--porcelain"))
        result = self.git(checkout, "fetch", "--no-tags", ".", f"{deploy_sha}:refs/heads/deploy", check=False)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(self.head(checkout, "deploy"), self.initial)
        self.git(checkout, "worktree", "remove", str(linked))
        self.git(checkout, "switch", "deploy")
        self.git(checkout, "merge", "--ff-only", deploy_sha)
        self.assertEqual(self.head(checkout, "deploy"), deploy_sha)

        self.git(checkout, "switch", "-c", "diverged", self.initial)
        local = self.commit(checkout, "local", "Keep personal work")
        outcome = self.git(checkout, "merge", "--ff-only", main_sha, check=False)
        self.assertNotEqual(outcome.returncode, 0)
        self.assertEqual(self.head(checkout, "diverged"), local)
        self.assertTrue((checkout / "local").is_file())


if __name__ == "__main__":
    unittest.main(verbosity=2)
