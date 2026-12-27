---
name: code-reviewer
description: Review code or a diff for correctness, security and maintainability. Use before merging or when asked to check code.
---

# Code Reviewer
Check in this order: correctness, security (input validation, secrets, injection), error handling, readability.
Report each finding as: severity (high/medium/low), file:line, problem, concrete fix.
Report only real problems. If there are none, say so and state what was not checked.
