#!/usr/bin/env python3
"""Create fictional users for isolated Keycloak exercises. No password output."""
from keycloak_admin import REALM, admin, secrets, user_id

config = secrets()
fixtures = [
    ("student.user", "Demo", "Viewer", "viewer@example.test", config["SECURITY_LAB_USER_PASSWORD"]),
    ("student.admin", "Demo", "Admin", "admin@example.test", config["SECURITY_LAB_ADMIN_PASSWORD"]),
]
for username, first, last, email, password in fixtures:
    profile = {
        "username": username, "firstName": first, "lastName": last,
        "email": email, "emailVerified": True, "enabled": True, "requiredActions": [],
    }
    existing = user_id(username)
    if existing:
        admin("PUT", "/" + REALM + "/users/" + existing, profile)
        print("USER_PRESENT", username)
    else:
        profile["credentials"] = [{
            "type": "password", "value": password, "temporary": False,
        }]
        admin("POST", "/" + REALM + "/users", profile)
        print("USER_CREATED", username)
assert all(user_id(user[0]) for user in fixtures)
print("TWO_DEMO_USERS_VERIFIED")
