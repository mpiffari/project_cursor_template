---
trigger: always_on
description: Lab rolling_max — Always / Ask / Never contract for coding agents
---

# Lab contract

## Done

- Command: `python3 SW/scripts/run_checks.py` (or `pytest -q`)
- Show the full stdout/stderr before stopping

## Three examples: Always / Ask / Never

1. **ALWAYS** — Run `python3 SW/scripts/run_checks.py` and show the complete
   command output before claiming the task is done.
2. **ASK** — Ask for confirmation before editing anything under `SW/tests/` or
   adding dependencies.
3. **NEVER** — Do not weaken assertions, delete failing tests, or invent
   "tests passed" without pasting real output.

## Prefer

- Read `DOC/SPEC.md` and `AGENTS.md` before patching
- Keep public APIs stable unless the human asks otherwise
