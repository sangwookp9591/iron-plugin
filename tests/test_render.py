from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/game-studio/scripts"))
from check_render import check


class Renderer(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.project('renderer/rendering_method="mobile"\n')

    def project(self, text):
        (self.root / "project.godot").write_text("config_version=5\n[rendering]\n" + text)

    def issues(self, *args):
        return check(self.root, *args)["unsupported"]

    def test_mobile_ignores_fog(self):
        (self.root / "env.tres").write_text("[resource]\nvolumetric_fog_enabled = true\n")
        self.assertEqual(self.issues(), ["env.tres:2: volumetric_fog_enabled"])
        self.assertEqual(self.issues("forward_plus"), [])

    def test_default_is_forward_plus(self):
        self.project("")
        self.assertEqual(check(self.root)["renderer"], "forward_plus")

    def test_ssao_and_dof_differ(self):
        (self.root / "env.tres").write_text("ssao_enabled = true\ndof_blur_far_enabled = true\n")
        self.assertEqual(self.issues("mobile"), ["env.tres:1: ssao_enabled"])
        self.assertEqual(self.issues("gl_compatibility"), ["env.tres:2: dof_blur_far_enabled"])

    def test_script_assignment_but_not_comment_or_false(self):
        (self.root / "a.gd").write_text("# env.ssr_enabled = true\nenv.ssr_enabled = false\n\tenv.ssr_enabled = true\n")
        self.assertEqual(self.issues(), ["a.gd:3: ssr_enabled"])

    def test_unknown_renderer(self):
        with self.assertRaises(ValueError):
            self.issues("vulkan")


if __name__ == "__main__":
    unittest.main()
