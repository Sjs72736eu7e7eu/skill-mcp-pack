# Skill & MCP Pack

8 skills and 2 MCP servers, ready to use.

## Install the skills (Claude Code)
```bash
mkdir -p ~/.claude/skills && cp -r skills/* ~/.claude/skills/
```

## Install the MCP servers
Inside this folder (Linux and macOS):
```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
claude mcp add persian-tools -- "$PWD/.venv/bin/python" "$PWD/mcp/persian_tools.py"
claude mcp add project-inspector -- "$PWD/.venv/bin/python" "$PWD/mcp/project_inspector.py" /path/to/your/project
```

## Skills
| Name | What it does |
|---|---|
| prompt-architect | Turns a rough idea into a precise prompt |
| bug-hunter | Reproduces the bug first, then fixes it |
| code-reviewer | Reviews code |
| security-check | Security audit of your own project |
| ui-polish | Improves the look of a user interface |
| readme-star | Writes a GitHub README |
| persian-writer | Natural Persian writing |
| project-planner | Breaks a large project into phases |

## MCP servers
- **persian-tools**: Jalali dates, Persian yeh/kaf normalization, digit conversion
- **project-inspector**: read-only; file listing, TODO search, stats
