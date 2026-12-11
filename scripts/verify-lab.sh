#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
if [[ -d /opt/homebrew/opt/node@24/bin ]]; then
  export PATH="/opt/homebrew/opt/node@24/bin:$PATH"
fi
if [[ "$(uname -s)" == "Darwin" ]]; then
  export JAVA_HOME="$(/usr/libexec/java_home -v 21)"
fi

python3 scripts/wait_keycloak.py
mvn -B -ntp clean verify
python3 scripts/test_password_grant.py
python3 scripts/inspect_jwt_claims.py
python3 scripts/test_refresh_token.py
python3 scripts/test_client_credentials.py
python3 scripts/test_token_policy.py
python3 scripts/verify_spring_security.py
(cd angular-client && npm run build && npm run e2e)
echo "FULL_OIDC_SECURITY_LAB_VERIFIED"
