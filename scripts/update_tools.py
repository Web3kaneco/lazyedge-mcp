"""Write tools.json from the live LazyEdge MCP server's tools/list answer.

    python scripts/update_tools.py          # writes tools.json
    python scripts/update_tools.py --check  # exits 1 if tools.json differs from the live list

The server is hosted at https://api.lazyedge.net/v1/mcp, so this repository holds no server code. Directories that
count a server's tools by reading its repository read this file instead. It is the tools/list result exactly as the
server returns it, with no timestamp, so the daily job commits only when a tool really changes. Standard library only.
"""
from __future__ import annotations

import json
import sys
import urllib.request
from pathlib import Path

SERVER = "https://api.lazyedge.net/v1/mcp"
OUT = Path(__file__).resolve().parent.parent / "tools.json"


def live_tools() -> dict:
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "tools/list"}).encode()
    req = urllib.request.Request(SERVER, data=body, headers={
        "Content-Type": "application/json", "Accept": "application/json, text/event-stream",
        "User-Agent": "lazyedge-mcp-tools-refresh"})
    with urllib.request.urlopen(req, timeout=30) as r:
        answer = json.loads(r.read())
    tools = (answer.get("result") or {}).get("tools")
    if not tools:
        raise SystemExit(f"no tools in the answer: {json.dumps(answer)[:300]}")
    return {"server": SERVER, "transport": "streamable-http", "tools": tools}


def main(argv: list[str]) -> int:
    text = json.dumps(live_tools(), indent=2, ensure_ascii=False) + "\n"
    if "--check" in argv:
        same = OUT.exists() and OUT.read_text(encoding="utf-8") == text
        print("tools.json matches the live server" if same else "tools.json differs from the live server")
        return 0 if same else 1
    OUT.write_text(text, encoding="utf-8", newline="\n")
    print(f"wrote {OUT.name}: {len(json.loads(text)['tools'])} tools")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
