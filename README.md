# پک اسکیل و MCP

۸ اسکیل و ۲ سرور MCP، آماده‌ی استفاده.

## نصب اسکیل‌ها (Claude Code)
```bash
mkdir -p ~/.claude/skills && cp -r skills/* ~/.claude/skills/
```

## نصب MCPها
داخل همین پوشه (لینوکس و مک):
```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
claude mcp add persian-tools -- "$PWD/.venv/bin/python" "$PWD/mcp/persian_tools.py"
claude mcp add project-inspector -- "$PWD/.venv/bin/python" "$PWD/mcp/project_inspector.py" /path/to/your/project
```

## اسکیل‌ها
| نام | کار |
|---|---|
| prompt-architect | ایده‌ی خام را به پرامپت دقیق تبدیل می‌کند |
| bug-hunter | اول باگ را بازتولید می‌کند، بعد رفع |
| code-reviewer | بازبینی کد |
| security-check | بررسی امنیت پروژه‌ی خودتان |
| ui-polish | بهتر کردن ظاهر رابط کاربری |
| readme-star | نوشتن README گیت‌هاب |
| persian-writer | نگارش فارسی طبیعی |
| project-planner | خرد کردن پروژه‌ی بزرگ به فازها |

## MCPها
- **persian-tools**: تاریخ شمسی، اصلاح ی و ک، تبدیل ارقام
- **project-inspector**: فقط‌خواندنی؛ لیست فایل، پیدا کردن TODO، آمار
