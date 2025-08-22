#!/usr/bin/env bash
# Placeholder launcher for Burp Suite Community (if installed)
if command -v burpsuite >/dev/null 2>&1; then
  burpsuite &
  echo "Launched Burp Suite in background."
else
  echo "Burp Suite not found in PATH."
fi
