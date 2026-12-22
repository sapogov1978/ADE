"""Проверки локальных хуков без соединения с GitHub."""

import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
ORIGIN = "https://github.com/sapogov1978/ADE.git"


class TestGitHooks(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.repo = Path(temp.name)
        self.env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        self.env.update(GIT_CONFIG_GLOBAL=str(self.repo / "global.gitconfig"), GIT_CONFIG_NOSYSTEM="1")
        shutil.copytree(ROOT / ".githooks", self.repo / ".githooks")
        self.call("git", "init", "-q")
        self.call("git", "remote", "add", "origin", ORIGIN)

    def install(self):
        self.call("sh", ROOT / "tools/install_git_hooks.sh")

    def configure(self, scope="--local", name="Ada Example", email="ada@example.invalid"):
        self.call("git", "config", scope, "user.name", name)
        self.call("git", "config", scope, "user.email", email)

    def call(self, *args, stdin="", error=None, **env):
        result = subprocess.run(args, input=stdin, cwd=self.repo, text=True,
                                capture_output=True, env={**self.env, **env})
        if error:
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(error, result.stderr)
        else:
            self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout.strip()

    def test_installer_preserves_local_identity_on_reinstall(self):
        self.configure()
        self.install()
        self.install()
        self.assertEqual(self.call("git", "config", "--local", "core.hooksPath"), ".githooks")
        self.assertEqual(self.call("git", "config", "--local", "user.name"), "Ada Example")
        self.assertEqual(self.call("git", "config", "--local", "user.email"), "ada@example.invalid")
        self.call(".githooks/pre-commit")

    def test_installer_does_not_shadow_global_identity(self):
        self.configure("--global", "Другой участник", "dev@example.invalid")
        self.install()
        config = self.call("git", "config", "--local", "--list")
        self.assertNotIn("user.name=", config)
        self.assertNotIn("user.email=", config)
        self.assertEqual(self.call("git", "config", "user.name"), "Другой участник")
        self.assertEqual(self.call("git", "config", "user.email"), "dev@example.invalid")
        self.call(".githooks/pre-commit")

    def test_installer_never_supplies_missing_identity(self):
        self.install()
        self.call(".githooks/pre-commit", error="user.name")
        self.call("git", "config", "user.name", "Ada Example")
        self.call(".githooks/pre-commit", error="user.email")
        self.call(".githooks/pre-push", "origin", ORIGIN, error="user.email")

    def test_legacy_owner_override_requires_review(self):
        account = ORIGIN.split("/")[-2]
        address = f"42+{account}@users.noreply.github.com"
        self.configure("--global")
        self.configure("--local", account, address)
        self.install()
        self.call(".githooks/pre-commit", error="старой установки")
        self.call(".githooks/pre-push", "origin", ORIGIN, error="старой установки")
        self.call("git", "config", "--local", "--unset", "user.name")
        self.call("git", "config", "--local", "--unset", "user.email")
        self.call(".githooks/pre-commit")

    def test_local_pin_detects_unintended_change(self):
        self.configure()
        self.call("git", "config", "--local", "ade.expectedIdentity", "Ada Example <ada@example.invalid>")
        self.install()
        self.call(".githooks/pre-commit")
        self.call("git", "config", "user.email", "unexpected@example.invalid")
        self.call(".githooks/pre-commit", error="ade.expectedIdentity")
        self.call(".githooks/pre-push", "origin", ORIGIN, error="ade.expectedIdentity")

    def test_commit_requires_personal_identity_origin_and_changelog(self):
        self.configure()
        self.install()
        hook = ".githooks/pre-commit"
        self.call(hook)
        self.call(hook, GIT_AUTHOR_EMAIL="other@example.invalid", error="GIT_AUTHOR_IDENT")
        self.call(hook, GIT_COMMITTER_NAME="Other", error="GIT_COMMITTER_IDENT")
        (self.repo / "file").write_text("test\n")
        self.call("git", "add", "file")
        self.call(hook, error="CHANGELOG.md")
        self.call("git", "remote", "set-url", "--push", "origin", "https://example.invalid/")
        self.call(hook, error="origin")

    def test_push_checks_full_new_history_and_destination(self):
        self.configure()
        self.install()
        hook = ".githooks/pre-push"
        self.call(hook, "other", ORIGIN, error="origin")
        self.call(hook, "origin", "https://example.invalid/", error="origin")
        tree = self.call("git", "write-tree")
        first = self.call("git", "commit-tree", tree, "-m", "first",
                          GIT_AUTHOR_EMAIL="other@example.invalid")
        last = self.call("git", "commit-tree", tree, "-p", first, "-m", "last")
        update = f"refs/heads/main {last} refs/heads/main "
        self.call(hook, "origin", ORIGIN, stdin=update + "0" * len(first) + "\n", error=first[:7])
        self.call(hook, "origin", ORIGIN, stdin=update + first + "\n")
        self.call("git", "update-ref", "refs/remotes/origin/main", first)
        self.call(hook, "origin", ORIGIN, stdin=update + "0" * len(first) + "\n")
