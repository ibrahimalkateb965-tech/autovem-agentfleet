"""Regression checks for the Brain CLI's filesystem behavior."""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent


class BrainCommandsTest(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.workspace = Path(temporary.name)
        self.vault = self.workspace / "Team Notes"

    def command(self, action, *arguments):
        return subprocess.run(
            [sys.executable, "-X", "utf8", "-m", "tools.cli", "brain", action,
             str(self.vault), *arguments],
            cwd=ROOT,
            capture_output=True,
            encoding="utf-8",
        )

    def test_initializer_creates_notes_and_keeps_custom_content_on_retry(self):
        first = self.command("init")
        self.assertEqual(first.returncode, 0, first.stderr)
        home = self.vault / "00_Home.md"
        self.assertTrue((self.vault / "03_Workflows").is_dir())
        self.assertTrue((self.vault / "_templates" / "workflow.md").is_file())
        self.assertFalse((self.vault / ".obsidian").exists())

        home.write_text("# Custom home", encoding="utf-8")
        second = self.command("init")
        self.assertEqual(second.returncode, 0, second.stderr)
        self.assertIn("Created 0 starter notes", second.stdout)
        self.assertEqual(home.read_text(encoding="utf-8"), "# Custom home")

    def test_daily_note_uses_the_selected_date_and_preserves_existing_entry(self):
        init = self.command("init")
        self.assertEqual(init.returncode, 0, init.stderr)

        first = self.command("daily", "--date", "2026-12-01")
        self.assertEqual(first.returncode, 0, first.stderr)
        note = self.vault / "06_Daily" / "2026-12-01.md"
        text = note.read_text(encoding="utf-8")
        self.assertIn("# 2026-12-01", text)
        self.assertIn("## Pilot", text)
        self.assertNotIn("YYYY-MM-DD", text)

        note.write_text("Existing session", encoding="utf-8")
        second = self.command("daily", "--date", "2026-12-01")
        self.assertEqual(second.returncode, 0, second.stderr)
        self.assertEqual(note.read_text(encoding="utf-8"), "Existing session")

    def test_initializer_reports_a_conflict_before_writing_other_notes(self):
        self.vault.mkdir()
        (self.vault / "02_Projects").write_text("Existing file", encoding="utf-8")

        result = self.command("init")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("02_Projects", result.stderr)
        self.assertFalse((self.vault / "00_Home.md").exists())

    def test_daily_call_to_an_uninitialized_directory_does_not_create_it(self):
        result = self.command("daily", "--date", "2026-12-01")
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(self.vault.exists())

    def test_nested_external_link_is_refused(self):
        self.vault.mkdir()
        outside = self.workspace / "outside"
        outside.mkdir()
        try:
            (self.vault / "_templates").symlink_to(outside, target_is_directory=True)
        except OSError:
            self.skipTest("This account cannot create symbolic links.")

        result = self.command("init")
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(list(outside.iterdir()), [])


if __name__ == "__main__":
    unittest.main()
