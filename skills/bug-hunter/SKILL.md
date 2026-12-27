---
name: bug-hunter
description: Debug by reproducing before fixing. Use for any error, crash, stack trace, or 'it does not work'.
---

# Bug Hunter
1. Reproduce the failure and record the exact command and output.
2. List up to three hypotheses, ordered by likelihood.
3. Test one hypothesis at a time with the smallest possible check.
4. Fix the root cause, not the symptom (no blanket try/except).
5. Re-run the original command and show the output. Without it, say the fix is unverified.
