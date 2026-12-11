#!/usr/bin/env python3
"""9D — confidential client credentials, service-account identity and roles."""
import base64
import json
from keycloak_admin import secrets
from oauth_client import token_request

config = secrets()
params = {
    "grant_type": "client_credentials",
    "client_id": "service-lab",
    "client_secret": config["SECURITY_LAB_CLIENT_SECRET"],
}
status, tokens = token_request(params)
assert status == 200 and tokens.get("access_token"), (status, tokens.get("error"))
assert not tokens.get("refresh_token"), "Service accounts normally do not receive refresh tokens"
parts = tokens["access_token"].split(".")
payload = json.loads(base64.urlsafe_b64decode(parts[1] + "=" * (-len(parts[1]) % 4)))
assert "SERVICE_READ" in payload.get("realm_access", {}).get("roles", [])
assert payload.get("preferred_username", "").startswith("service-account-")
print("CLIENT_CREDENTIALS_SUCCESS; service account token has SERVICE_READ, no refresh token")

status, error = token_request({
    "grant_type": "client_credentials", "client_id": "service-lab",
    "client_secret": "deliberately-incorrect-secret",
})
assert status == 401 and error.get("error") in {"invalid_client", "unauthorized_client"}, (status, error)
print("CLIENT_CREDENTIALS_WRONG_SECRET_REJECTED_401")
