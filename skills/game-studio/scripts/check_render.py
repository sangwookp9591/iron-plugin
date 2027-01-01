"""Find enabled effects the Godot renderer does not support. Read-only, text files only."""
import json
import os
from pathlib import Path
import re
import sys

RENDERERS = ("forward_plus", "mobile", "gl_compatibility")
# Property -> renderers that support it (Godot 4 docs, checked 2027-01-01).
SUPPORT = {
    "volumetric_fog_enabled": {"forward_plus"},
    "ssr_enabled": {"forward_plus"},
    "ssil_enabled": {"forward_plus"},
    "sdfgi_enabled": {"forward_plus"},
    "subsurf_scatter_enabled": {"forward_plus"},
    "ssao_enabled": {"forward_plus", "gl_compatibility"},
    "dof_blur_far_enabled": {"forward_plus", "mobile"},
    "dof_blur_near_enabled": {"forward_plus", "mobile"},
}
ENABLED = re.compile(r"^[ \t]*(?:[\w$%/]+\.)*(" + "|".join(SUPPORT) + r")[ \t]*=[ \t]*true\b", re.M)
METHOD = re.compile(r'^renderer/rendering_method="(\w+)"', re.M)


def check(root, renderer=None):
    config = (root / "project.godot").read_text(encoding="utf-8")
    if renderer is None:
        found = METHOD.search(config)
        renderer = found.group(1) if found else "forward_plus"
    if renderer not in RENDERERS:
        raise ValueError(f"unknown renderer: {renderer}")
    issues = []
    for folder, dirs, files in os.walk(root):
        dirs[:] = sorted(d for d in dirs if d not in {".git", ".godot"})
        for name in sorted(files):
            if not name.endswith((".tscn", ".tres", ".gd")):
                continue
            path = Path(folder, name)
            text = path.read_text(encoding="utf-8", errors="replace")
            for match in ENABLED.finditer(text):
                if renderer not in SUPPORT[match.group(1)]:
                    line = text.count("\n", 0, match.start(1)) + 1
                    issues.append(f"{path.relative_to(root)}:{line}: {match.group(1)}")
    return {"renderer": renderer, "unsupported": issues}


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        sys.exit("usage: python3 check_render.py PROJECT [forward_plus|mobile|gl_compatibility]")
    try:
        result = check(Path(sys.argv[1]), *sys.argv[2:])
    except (OSError, ValueError) as error:
        sys.exit(str(error))
    print(json.dumps(result, ensure_ascii=False, indent=2))
    sys.exit(int(bool(result["unsupported"])))
