"""Check declared asset handoffs. Never execute manifest commands."""
import json
from pathlib import Path
import sys


def check(manifest):
    base = manifest.resolve().parent
    data = json.loads(manifest.read_text(encoding="utf-8"))
    issues = []
    seen = set()

    def require(obj, keys, location):
        if not isinstance(obj, dict):
            issues.append(f"{location}: object required")
            return False
        for key in keys:
            value = obj.get(key)
            if not isinstance(value, str) or not value.strip():
                issues.append(f"{location}: missing {key}")
            elif key in ("scene", "capture", "target", "knowledge", "source", "consumer"):
                path = (base / value).resolve()
                if Path(value).is_absolute() or not path.is_relative_to(base) or not path.is_file():
                    issues.append(f"{location}: invalid {key} {value}")
        return True

    scenes = data.get("scenes") if isinstance(data, dict) else None
    if not isinstance(scenes, list) or not scenes:
        return ["scenes: nonempty list required"]
    for i, scene in enumerate(scenes):
        loc = f"scenes[{i}]"
        if not require(scene, ("id", "goal", "target", "capture", "scene", "reproduce", "knowledge"), loc):
            continue
        name = str(scene.get("id"))
        if name in seen:
            issues.append(f"{loc}: duplicate id {name}")
        seen.add(name)
        if (base / str(scene.get("target"))).resolve() == (base / str(scene.get("capture"))).resolve():
            issues.append(f"{loc}: target and capture use the same path")
        assets = scene.get("assets")
        if not isinstance(assets, list) or not assets:
            issues.append(f"{loc}: assets required")
            continue
        for j, asset in enumerate(assets):
            require(asset, ("source", "consumer", "contract"), f"{loc}.assets[{j}]")
    return issues


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: python3 check_studio.py studio.json")
    try:
        problems = check(Path(sys.argv[1]))
    except (OSError, ValueError, RuntimeError) as error:
        sys.exit(str(error))
    print(json.dumps({"issues": problems}, ensure_ascii=False))
    sys.exit(int(bool(problems)))
