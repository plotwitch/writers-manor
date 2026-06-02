#!/bin/bash
# Push vesper-prompt-LIVE.md to the live Napster companion.
# Run from WSL2: bash push-prompt.sh

KEY="${NAPSTER_API_KEY:?Set NAPSTER_API_KEY (e.g. export it, or source the backend .env) before running}"
COMPANION="4bc71793-5b17-4af6-b65b-d9325aa1feea"
PROMPT_FILE="/mnt/c/Users/tasha/OmniAgent Hackathon/vesper-manor-hackathon/docs/vesper-prompt-LIVE.md"

# Strip the header (everything up to and including the --- line) before sending
PROMPT=$(awk '/^---$/{found++; next} found>=1{print}' "$PROMPT_FILE")

RESPONSE=$(curl -s -X PATCH \
  "https://companion-api.napster.com/public/companions/$COMPANION" \
  -H "X-Api-Key: $KEY" \
  -H "Content-Type: application/json" \
  -d "$(python3 -c "import json,sys; print(json.dumps({'assistantPrompt': sys.stdin.read()}))" <<< "$PROMPT")")

STATUS=$(echo "$RESPONSE" | python3 -c "import sys,json; print(json.load(sys.stdin).get('status','unknown'))" 2>/dev/null)
echo "Napster status: $STATUS"

if [ "$STATUS" = "completed" ]; then
  echo "Done. Hard-refresh the browser to get the new prompt."
else
  echo "Something went wrong. Full response:"
  echo "$RESPONSE"
fi
