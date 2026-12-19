"""Try Git operations without switching branches in this checkout."""

from pathlib import Path
from subprocess import check_output
from tempfile import TemporaryDirectory
from unittest import TestCase
from zipfile import ZipFile
import os


class Sandbox(TestCase):
    def setUp(self) -> None:
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.note = self.root / "a note.txt"
        self.git("init", "--initial-branch=base")
        self.note.write_bytes(b"first\n")
        self.git("add", self.note.name)
        self.git("commit", "-m", "initial snapshot")

    def git(self, *args: str) -> str:
        env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull)
        return check_output(
            [
                "git",
                "-c",
                "user.name=Example",
                "-c",
                "user.email=example@example.invalid",
                *args,
            ],
            cwd=self.root,
            env=env,
            text=True,
        ).strip()

    def test_commit_is_local_to_branch(self) -> None:
        base = self.git("rev-parse", "HEAD")
        self.git("switch", "--quiet", "-c", "experiment")
        self.note.write_bytes(b"second\n")
        self.git("commit", "-am", "edit the note")
        self.assertEqual(self.git("rev-parse", "HEAD^"), base)
        self.assertEqual(self.git("rev-parse", "base"), base)
        self.git("switch", "--quiet", "base")
        self.assertEqual(self.note.read_bytes(), b"first\n")

    def test_archive_contains_only_committed_bytes(self) -> None:
        self.note.write_bytes(b"pending\n")
        self.git("add", self.note.name)
        (self.root / "untracked.txt").touch()
        self.git("archive", "--format=zip", "--output=test.zip", "HEAD")
        with ZipFile(self.root / "test.zip") as archive:
            self.assertEqual(archive.namelist(), [self.note.name])
            self.assertEqual(archive.read(self.note.name), b"first\n")
