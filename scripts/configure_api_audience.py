#!/usr/bin/env python3
"""Bind access tokens to the security-api audience so APIs cannot accept unrelated JWTs."""
import base64
import json
from keycloak_admin import REALM, admin, client_id
from oauth_client import password_tokens, token_request
from keycloak_admin import secrets

for client_name in ("angular-spa", "postman-lab", "service-lab"):
    internal_id = client_id(client_name)
    assert internal_id, client_name
    url = "/" + REALM + "/clients/" + internal_id + "/protocol-mappers/models"
    existing = {entry["name"] for entry in admin("GET", url)}
    name = "security-api-audience"
    if name not in existing:
        admin("POST", url, {
            "name": name,
            "protocol": "openid-connect",
            "protocolMapper": "oidc-audience-mapper",
            "config": {
                "included.client.audience": "",
                "included.custom.audience": "security-api",
                "access.token.claim": "true",
                "id.token.claim": "false",
            },
        })
    print("AUDIENCE_MAPPER_PRESENT", client_name)

def jwt_audience(token):
    part = token.split(".")[1]
    return json.loads(base64.urlsafe_b64decode(part + "=" * (-len(part) % 4))).get("aud", [])

code, normal = password_tokens()
assert code == 200 and "security-api" in jwt_audience(normal["access_token"])
code, machine = token_request({
    "client_id": "service-lab", "grant_type": "client_credentials",
    "client_secret": secrets()["SECURITY_LAB_CLIENT_SECRET"],
})
assert code == 200 and "security-api" in jwt_audience(machine["access_token"])
print("SECURITY_API_AUDIENCE_VERIFIED_ON_USER_AND_SERVICE_TOKENS")
