---
name: lab-verify
description: Run lab checks and show real command output before claiming done.
---

# Lab verify

1. From the repository root, run `python3 SW/scripts/run_checks.py`.
2. Show the full stdout/stderr.
3. If red: stop and report failures.
4. If green: summarize the behavior change in the diff in at most 3 bullets.
5. Confirm that expected values under `SW/tests/` were not weakened.
