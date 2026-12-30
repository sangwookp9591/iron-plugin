import datetime
import importlib.util
import tempfile
import unittest
from pathlib import Path

script = Path(__file__).resolve().parents[1] / "skills/obsidian-map/scripts/vault.py"
spec = importlib.util.spec_from_file_location("vault", script)
vault = importlib.util.module_from_spec(spec)
spec.loader.exec_module(vault)

class VaultTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "연구 Notes"
        self.today = datetime.date.today()

    def test_repeat_keeps_edits(self):
        vault.create(self.root, "Research")
        note = self.root / "index.md"
        note.write_text("edited", encoding="utf-8")
        self.assertFalse(vault.create(self.root, "New")["created"])
        self.assertEqual(note.read_text(encoding="utf-8"), "edited")
        self.assertEqual(vault.check(self.root, self.today)["issues"], [])

    def test_existing_vault(self):
        self.root.mkdir()
        (self.root / "a.md").touch()
        with self.assertRaises(ValueError):
            vault.create(self.root, "test")
        self.assertEqual(len(list(self.root.iterdir())), 1)

    def test_dates_and_links(self):
        vault.create(self.root, "Book")
        (self.root / "a.md").write_text(
            "---\nstatus: current\nverified: bad\nreview_after: 2000-01-01\n---\n"
            "[[missing]] [[handoff#Title|name]] [[50-agent/handoff]]\n"
            "```\n[[sample]]\n```\n", encoding="utf-8")
        (self.root / "handoff.md").touch()
        (self.root / "10-human/private.md").write_text("[[ignore]]", encoding="utf-8")
        problems = "\n".join(vault.check(self.root, self.today)["issues"])
        for marker in ("missing source","invalid verified","review due","unresolved missing","ambiguous handoff"):
            self.assertIn(marker, problems)
        for marker in ("sample","ignore","ambiguous 50-agent"):
            self.assertNotIn(marker, problems)

if __name__ == "__main__":
    unittest.main()
