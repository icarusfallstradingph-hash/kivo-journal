#!/bin/bash
cd "$(dirname "$0")"
export PATH="/usr/local/bin:/opt/homebrew/bin:$PATH"
echo "Deploying Prop Journal to Vercel..."
if ! command -v npx >/dev/null 2>&1; then
  echo "Node.js is not installed on this Mac, so the Vercel tool can't run."
  read -n 1 -s -r -p "Press any key to close"; exit 1
fi
if ! npx --yes vercel@latest whoami >/dev/null 2>&1; then
  echo ""
  echo "=== Log in to Vercel ==="
  echo "A browser page will open (or click the link below). Approve it there."
  npx --yes vercel@latest login || { read -n 1 -s -r -p "Login failed. Press any key to close"; exit 1; }
fi
npx --yes vercel@latest deploy --prod --yes
echo ""
echo "Finished. You can close this window."
read -n 1 -s -r -p "Press any key to close"
