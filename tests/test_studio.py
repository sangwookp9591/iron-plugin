import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/game-studio/scripts"))
from check_studio import check

class Handoffs(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.manifest = self.root / "studio.json"
        self.scene = dict(id="tree", goal="See the fall", target="goal.png", capture="render.png",
                          scene="tree.tscn", reproduce="never-run-this",
                          knowledge="rules.md", assets=[dict(source="tree.svg", consumer="tree.gd", contract="foot pivot")])
        for path in ("goal.png","render.png","tree.tscn","rules.md","tree.svg","tree.gd"):
            (self.root/path).touch()

    def run_check(self):
        self.manifest.write_text(json.dumps({"scenes": [self.scene]}))
        return check(self.manifest)

    def test_separate_target(self):
        self.assertEqual(self.run_check(), [])
        self.scene["capture"]="./goal.png"
        self.assertTrue(self.run_check())

    def test_missing_consumer(self):
        (self.root/"tree.gd").unlink()
        self.assertTrue(self.run_check())

    def test_missing_recipe(self):
        self.scene["assets"][0].pop("contract")
        self.assertTrue(self.run_check())

if __name__ == "__main__":
    unittest.main()
