import subprocess
import tempfile
import unittest
from unittest.mock import patch

import cleanup_branches as policy


class CleanupTest(unittest.TestCase):
    def test_require_all_push_runs_and_market_validation(self):
        ok = dict(path="market.yml", status="completed", conclusion="success")
        self.assertTrue(policy.green([ok], "market.yml"))
        self.assertFalse(policy.green([ok], "other.yml"))
        for state in ("failure", "cancelled", "skipped", None):
            self.assertFalse(policy.green([ok, dict(ok, path="extra.yml", conclusion=state)], "market.yml"))
        self.assertFalse(policy.green([dict(ok, status="in_progress")], "market.yml"))

    def test_all_branch_names_except_main(self):
        for name in ("feature/new", "feat/a/b", "test/20270101", "release/v1", "fix/x",
                     "hotfix/x", "docs/a", "verify-20270101", "testing", "自定义分支"):
            self.assertTrue(policy.eligible(name, False, set()))
            self.assertFalse(policy.eligible(name, True, set()))
            self.assertFalse(policy.eligible(name, False, {name}))
        for name in ("main", "", "refs/tags/test/a"):
            self.assertFalse(policy.eligible(name, False, set()))

    def test_open_pr_in_either_direction(self):
        pr = {"base": {"ref": "test/a"}, "head": {"ref": "feature/a"}}
        self.assertEqual(policy.in_use([pr]), {"test/a", "feature/a"})

    def test_squash_or_rebase_needs_exact_merged_head_and_reachable_merge(self):
        pr = dict(merged_at="today", merge_commit_sha="merged", base={"ref": "main"},
                  head={"ref": "feat/a", "sha": "old", "repo": {"full_name": "o/r"}})
        with patch.object(policy, "contains", side_effect=lambda tip, main: tip == "merged"), \
                patch.object(policy, "pages", return_value=[pr]):
            def merged(tip="old"):
                return policy.merged("o/r", "feat/a", tip, "main-sha")
            self.assertTrue(merged())
            self.assertFalse(merged("new"))
            self.assertFalse(policy.merged("fork/r", "feat/a", "old", "main-sha"))
            self.assertFalse(merged("unknown"))
            pr["base"]["ref"] = "test/a"
            self.assertFalse(merged())
            pr["base"]["ref"] = "main"
            pr["merge_commit_sha"] = "unreachable"
            self.assertFalse(merged())

    def test_compare_and_delete(self):
        # 只在临时本地仓库模拟远端。检查后又推送的提交必须保留。
        with tempfile.TemporaryDirectory() as root:
            def git(*args):
                return subprocess.check_output(["git", "-C", root, *args], text=True).strip()
            git("init", "-q", "-b", "main")
            git("config", "user.name", "test")
            git("config", "user.email", "test@example.invalid")
            git("commit", "--allow-empty", "-qm", "one")
            old = git("rev-parse", "HEAD")
            git("commit", "--allow-empty", "-qm", "two")
            tip = git("rev-parse", "HEAD")
            git("remote", "add", "origin", root)
            with self.assertRaises(ValueError):
                policy.delete("main", tip, root)
            for name in ("test/a", "release/v1", "fix/x", "hotfix/x", "v1.0.9", "custom"):
                git("branch", name, tip)
                git("tag", name, tip)
                with self.assertRaises(subprocess.CalledProcessError):
                    policy.delete(name, old, root)
                self.assertEqual(git("rev-parse", "refs/heads/" + name), tip)
                policy.delete(name, tip, root)
                self.assertEqual(git("rev-parse", "refs/tags/" + name), tip)
            self.assertEqual(git("for-each-ref", "--format=%(refname)", "refs/heads"), "refs/heads/main")
            self.assertEqual(git("rev-parse", "refs/heads/main"), tip)

    @patch.dict("os.environ", GITHUB_REPOSITORY="o/r", VALIDATED_SHA="main-sha",
                MARKET_WORKFLOW="market.yml")
    def test_recheck_main_and_open_pr_before_deletion(self):
        main = {"commit": {"sha": "main-sha"}}
        newer = {"commit": {"sha": "updated"}}
        branch = dict(name="feature/a", protected=False, commit={"sha": "merged"})
        run = dict(path="market.yml", status="completed", conclusion="success")
        pr = {"base": {"ref": "main"}, "head": {"ref": "feature/a"}}
        with patch.object(policy, "api") as api, patch.object(policy, "pages") as pages, \
                patch.object(policy, "merged", return_value=True), patch.object(policy, "delete") as delete:
            api.return_value = main
            pages.side_effect = [[dict(run, conclusion="failure")]]
            policy.main()
            delete.assert_not_called()
            for current, pulls in ((newer, []), (main, [pr]), (main, [])):
                api.side_effect = [main, current]
                pages.side_effect = [[run], [], [branch], pulls]
                policy.main()
                if pulls or current == newer:
                    delete.assert_not_called()
            delete.assert_called_once_with("feature/a", "merged")

    @patch.dict("os.environ", GITHUB_REPOSITORY="o/r", VALIDATED_SHA="main-sha",
                MARKET_WORKFLOW="market.yml")
    @patch.object(policy, "delete")
    @patch.object(policy, "pages")
    @patch.object(policy, "api")
    def test_mixed_branches_after_green_ci(self, api, pages, delete):
        run = dict(path="market.yml", status="completed", conclusion="success")
        branches = [dict(name=name, protected=name == "stable", commit={"sha": tip})
                    for name, tip in (("main", "main-sha"), ("stable", "main-sha"),
                                      ("release/v1", "landed"), ("hotfix/new", "pending"))]
        main = {"commit": {"sha": "main-sha"}}
        api.side_effect = [main, {"status": "ahead"}, main, {"status": "diverged"}]
        pages.side_effect = [[run], [], branches, [], []]
        policy.main()
        delete.assert_called_once_with("release/v1", "landed")

    @patch.object(policy, "api")
    def test_compare_order(self, api):
        for status in ("identical", "ahead", "behind", "diverged"):
            api.return_value = {"status": status}
            self.assertEqual(policy.contains("tip", "main"), status in ("identical", "ahead"))
            api.assert_called_with("compare/tip...main?per_page=1")
