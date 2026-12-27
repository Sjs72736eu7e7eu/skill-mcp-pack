---
name: prompt-architect
description: Turn a rough idea into a precise build prompt for an AI agent. Use whenever the user asks for a prompt, a spec, or says an AI keeps misunderstanding them.
---

# Prompt Architect
1. Extract the goal, the target user, the platform and the hard limits from what was said. Ask at most one question, only if the goal is unclear.
2. Write the prompt with these sections: Context, Goal, Scope (in / out), Tech stack, Phases, Acceptance checks.
3. Every acceptance check must be observable: a command to run or a behaviour to see. Words like "high quality" cannot be checked, so replace them.
4. Keep the first phase small enough to run end to end.
