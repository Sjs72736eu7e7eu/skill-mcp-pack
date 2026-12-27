"""Read-only MCP server that inspects one project folder."""
import os
import sys
from collections import Counter
from pathlib import Path

from mcp.server.fastmcp import FastMCP

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
SKIP = {".git", "node_modules", "__pycache__", ".venv", "venv", "dist", "build"}
mcp = FastMCP("project-inspector")


def files():
    for base, dirs, names in os.walk(ROOT):
        dirs[:] = sorted(d for d in dirs if d not in SKIP)
        for name in sorted(names):
            path = Path(base) / name
            if not path.is_symlink():
                yield path


@mcp.tool()
def list_files(limit: int = 200) -> list[str]:
    """List project files (relative paths)."""
    out = []
    for path in files():
        if len(out) >= limit:
            break
        out.append(path.relative_to(ROOT).as_posix())
    return out


@mcp.tool()
def find_todos(limit: int = 100) -> list[str]:
    """Find TODO and FIXME comments."""
    out = []
    for path in files():
        if path.stat().st_size > 1_000_000:
            continue
        lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
        for number, line in enumerate(lines, 1):
            if "TODO" in line or "FIXME" in line:
                out.append(f"{path.relative_to(ROOT).as_posix()}:{number}: {line.strip()[:160]}")
                if len(out) >= limit:
                    return out
    return out


@mcp.tool()
def stats() -> dict[str, int]:
    """Count files by extension."""
    return dict(Counter(p.suffix or "(none)" for p in files()).most_common(20))


if __name__ == "__main__":
    mcp.run()
