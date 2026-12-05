#!/bin/bash
# Didactic hook: ask before risky shell patterns when run_command executes.
input=$(cat)

command=$(python3 -c '
import json, sys
try:
    data = json.load(sys.stdin)
    args = data.get("toolCall", {}).get("args", {})
    print(args.get("CommandLine", ""))
except Exception:
    print("")
' <<< "$input")

if printf '%s' "$command" | grep -qE 'rm -rf|git push|sudo '; then
  python3 -c '
import json, sys
cmd = sys.argv[1]
print(json.dumps({
    "decision": "ask",
    "reason": f"Hook didattico: il comando \x27{cmd}\x27 richiede conferma umana prima di procedere."
}))
' "$command"
else
  printf '{}\n'
fi
