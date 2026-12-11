#!/usr/bin/env python3
"""Configure demo OAuth2 clients: public SPA, password-test, confidential service."""
from keycloak_admin import REALM, admin, client_id, secrets

entries = [
    {
        "clientId": "angular-spa", "name": "Angular SPA · Auth Code PKCE",
        "enabled": True, "protocol": "openid-connect", "publicClient": True,
        "standardFlowEnabled": True, "implicitFlowEnabled": False,
        "directAccessGrantsEnabled": False, "serviceAccountsEnabled": False,
        "redirectUris": ["http://localhost:4200/*", "http://127.0.0.1:4200/*"],
        "webOrigins": ["http://localhost:4200", "http://127.0.0.1:4200"],
        "attributes": {
            "pkce.code.challenge.method": "S256",
            "post.logout.redirect.uris": "http://127.0.0.1:4200/*##http://localhost:4200/*",
        },
    },
    {
        "clientId": "postman-lab", "name": "Only for professor's Password Grant demonstration",
        "enabled": True, "protocol": "openid-connect", "publicClient": True,
        "standardFlowEnabled": False, "implicitFlowEnabled": False,
        "directAccessGrantsEnabled": True, "serviceAccountsEnabled": False,
    },
    {
        "clientId": "service-lab", "name": "Confidential machine-to-machine service",
        "enabled": True, "protocol": "openid-connect", "publicClient": False,
        "secret": secrets()["SECURITY_LAB_CLIENT_SECRET"],
        "clientAuthenticatorType": "client-secret",
        "standardFlowEnabled": False, "implicitFlowEnabled": False,
        "directAccessGrantsEnabled": False, "serviceAccountsEnabled": True,
    },
]
for client in entries:
    existing = client_id(client["clientId"])
    if existing:
        admin("PUT", "/" + REALM + "/clients/" + existing, client)
        print("CLIENT_UPDATED", client["clientId"])
    else:
        admin("POST", "/" + REALM + "/clients", client)
        print("CLIENT_CREATED", client["clientId"])

ids = {entry["clientId"] for entry in admin("GET", "/" + REALM + "/clients")}
assert all(c["clientId"] in ids for c in entries)
print("THREE_OIDC_CLIENTS_VERIFIED")
