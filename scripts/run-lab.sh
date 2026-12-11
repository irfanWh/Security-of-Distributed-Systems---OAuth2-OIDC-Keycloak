#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
python3 scripts/setup-local-secrets.py

# Keep old Keycloak 19 isolated on localhost; platform matches host architecture.
docker compose config --quiet
docker compose up -d keycloak
python3 scripts/wait_keycloak.py
python3 scripts/admin_check.py
python3 scripts/create_realm.py
python3 scripts/provision_clients.py
python3 scripts/provision_users.py
python3 scripts/provision_roles.py
python3 scripts/assign_roles.py
python3 scripts/configure_api_audience.py
python3 scripts/configure_token_policy.py

if [[ -d /opt/homebrew/opt/node@24/bin ]]; then
  export PATH="/opt/homebrew/opt/node@24/bin:$PATH"
fi
if [[ "$(uname -s)" == "Darwin" ]]; then
  export JAVA_HOME="$(/usr/libexec/java_home -v 21)"
fi

mvn -B -ntp -DskipTests package
if [[ ! -d angular-client/node_modules ]]; then
  (cd angular-client && npm ci)
fi
python3 scripts/start_services.py --angular

echo "AUTHLAB_READY: http://127.0.0.1:4200/"
echo "KEYCLOAK_ADMIN: http://127.0.0.1:8180/admin/"
echo "SPRING_GATEWAY: http://127.0.0.1:8889/"
echo "Demo user passwords are only in local .env and must never be committed."
