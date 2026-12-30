"""Read-only Godot studio inventory. Python 3.10+."""
import json,os,sys,shutil
from pathlib import Path
base=Path(sys.argv[1] if len(sys.argv)>1 else '.').resolve(strict=True)
if not base.is_dir(): raise SystemExit("Expected project directory")
data=dict(games=[],vaults=[],mcp_config=[],harness=[],tools={k:shutil.which(os.getenv(k.upper()+"_BIN",k)) for k in ("blender","godot")})
for path,dirs,files in os.walk(base):
    p=Path(path)
    dirs[:]=sorted(d for d in dirs if d not in {'.git','.godot','.venv','node_modules','__pycache__','.obsidian','.codex'} and not (p/d).is_symlink())
    rel=str(p.relative_to(base))
    if 'project.godot' in files:
        data['games'].append(dict(path=rel,cheetah_files=(p/'addons/purr/plugin.cfg').is_file()))
    if (p/'.obsidian').is_dir() or p.name=='vault': data['vaults'].append(rel)
    if (p/'.codex/config.toml').is_file(): data['mcp_config'].append(rel)
    if 'studio.py' in files: data['harness'].append(rel)
print(json.dumps(data,ensure_ascii=False,indent=2))
