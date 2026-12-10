#!/usr/bin/env python3
"""Create explicit application realm roles without granting admin console access."""
from keycloak_admin import REALM, admin

roles = {
    "LAB_USER": "Read protected business resources",
    "LAB_ADMIN": "Read and modify protected business resources",
    "SERVICE_READ": "Machine-to-machine read-only API access",
}
existing = {role["name"] for role in admin("GET", "/" + REALM + "/roles")}
for name, description in roles.items():
    if name in existing:
        print("ROLE_PRESENT", name)
    else:
        admin("POST", "/" + REALM + "/roles", {"name": name, "description": description})
        print("ROLE_CREATED", name)
current = {role["name"] for role in admin("GET", "/" + REALM + "/roles")}
assert roles.keys() <= current
print("THREE_RBAC_ROLES_VERIFIED")
