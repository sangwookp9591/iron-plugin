"""Run with uv run --with mcp==1.30.0 python tests/test_vault_mcp.py."""
import asyncio
from pathlib import Path
import sys
import tempfile
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

SCRIPT = Path(__file__).resolve().parents[1] / "skills/obsidian-map/scripts/vault_mcp.py"

async def verify(root, write):
    args = [str(SCRIPT), "--vault", str(root)]
    if write:
        args += ["--write-dir", "50-agent"]
    async with stdio_client(StdioServerParameters(command=sys.executable, args=args)) as pipes:
        async with ClientSession(*pipes) as client:
            await client.initialize()
            names = {t.name for t in (await client.list_tools()).tools}
            assert ("write_note" in names) == write
            async def call(tool, error=False, **params):
                res = await client.call_tool(tool, params)
                assert bool(res.isError) == error, res
                return res.content
            await call("list_notes")
            await call("check_vault")
            for path in ("../outer.md", "10-human/private.md", ".obsidian/a.md", "C:/x.md"):
                await call("read_note", True, path=path)
            if write:
                path="50-agent/여행 계획.md"
                await call("write_note", path=path, content="draft")
                await call("write_note", True, path=path, content="replace")
                await call("write_note", True, path=path, previous="stale", content="bad")
                await call("write_note", True, path="index.md", content="bad")
                await call("write_note", path=path, previous="draft", content="final")
                assert (await call("read_note", path=path))[0].text=="final"
                assert "여행" in (await call("search_notes", query="final"))[0].text

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        root=Path(tmp)/"일반 노트"
        root.mkdir()
        asyncio.run(verify(root,False))
        asyncio.run(verify(root,True))
        print("MCP_OK")
