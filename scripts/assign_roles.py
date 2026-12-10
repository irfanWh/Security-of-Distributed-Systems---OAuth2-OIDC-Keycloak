#!/usr/bin/env python3
"""Assign least-privileged realm roles to users and the confidential service."""
from keycloak_admin import REALM, admin, client_id, user_id

bindings = {
    "student.user": "LAB_USER",
    "student.admin": "LAB_ADMIN",
}
svc = client_id("service-lab")
assert svc is not None, "Run provision_clients.py first"
service_account = admin("GET", "/" + REALM + "/clients/" + svc + "/service-account-user")
bindings[service_account["username"]] = "SERVICE_READ"

for username, role in bindings.items():
    uid = service_account["id"] if username == service_account["username"] else user_id(username)
    assert uid, f"Missing demo identity {username}"
    path = "/" + REALM + "/users/" + uid + "/role-mappings/realm"
    mapped = {entry["name"] for entry in admin("GET", path)}
    if role not in mapped:
        entry = admin("GET", "/" + REALM + "/roles/" + role)
        admin("POST", path, [entry])
    assert role in {entry["name"] for entry in admin("GET", path)}
    print("ROLE_MAPPING_VERIFIED", username, role)
print("RBAC_LEAST_PRIVILEGE_ASSIGNMENTS_OK")
