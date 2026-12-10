#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
docker compose config --quiet
docker compose up -d keycloak
python3 scripts/wait_keycloak.py
echo "Open Keycloak 19 locally: http://127.0.0.1:8180/"
echo "Step 3 configures the initial administrator."
