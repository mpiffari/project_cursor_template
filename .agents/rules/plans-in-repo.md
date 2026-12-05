---
trigger: always_on
description: Save execution and code-change plans as markdown under .cursor/plans
---

# Plans live in the repository

Save every execution plan and every plan of code changes as a Markdown
file inside this repository, under `.cursor/plans/`.

A plan that exists only in chat, or only under the user-level Cursor
plans folder (`~/.cursor/plans/`), is not done.

## How

- Path: `.cursor/plans/<short-kebab-name>.md`
- Format: Markdown (`.md`), not `.plan.md` outside the repo
- Create the folder if it does not exist
- One file per plan; update that file when the plan changes
- Include the goal, the files to touch, and how to verify

## Example

MySQL optional layer:

```text
.cursor/plans/mysql-optional-layer.md
```

```markdown
# MySQL optional layer

## Goal
Persist rolling_max runs in Docker MySQL without changing run_checks.py.

## Files
- docker-compose.yml
- SW/sql/init.sql
- SW/src/db/runs.py

## Verify
python3 SW/scripts/run_checks.py
```
