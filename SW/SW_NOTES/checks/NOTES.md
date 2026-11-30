# checks — notes

- Done command: `python3 SW/scripts/run_checks.py`
- Alternative: `python3 -m pytest -q` if pytest is available
- Always paste full stdout/stderr before claiming green
- Current run (2026-11-30): exit 1, `2 failed` — `[1, 3, 2, 5]` and `[5, 4, 3]` return the input unchanged; `[]` passes
