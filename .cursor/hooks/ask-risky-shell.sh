#!/bin/bash
# Didactic hook: ask before risky shell patterns matched by hooks.json matcher.
input=$(cat)
command=$(printf '%s' "$input" | sed -n 's/.*"command"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/p' | head -1)

cat << EOF
{
  "continue": true,
  "permission": "ask",
  "user_message": "Comando potenzialmente rischioso: conferma richiesta.",
  "agent_message": "Hook didattico: il comando '$command' richiede conferma umana prima di procedere."
}
EOF
