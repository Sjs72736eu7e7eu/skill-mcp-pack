---
name: security-check
description: Defensive security audit of the user's own project. Use before publishing or deploying code.
---

# Security Check
Only audit code the user owns or is allowed to test.
1. Search for hard-coded keys, tokens and passwords, including `.env` files tracked by git.
2. Check user input paths: SQL, shell commands, file paths, HTML output.
3. Check authentication and authorization on every route.
4. Check dependencies with the ecosystem's audit tool (`npm audit`, `pip-audit`).
Output a table of findings with a fix for each. Never print a secret value in full.
