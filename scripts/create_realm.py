#!/usr/bin/env python3
"""Provision realm once from tracked public configuration."""
import json
from keycloak_admin import ROOT, REALM, admin

realms = admin("GET", "")
if any(item["realm"] == REALM for item in realms):
    print("REALM_PRESENT", REALM)
else:
    representation = json.loads((ROOT / "keycloak/realm-security-lab.json").read_text())
    assert representation["realm"] == REALM
    admin("POST", "", representation)
    print("REALM_CREATED", REALM)

info = admin("GET", "/" + REALM)
assert info["realm"] == REALM and info["enabled"]
print("REALM_VALIDATED", REALM)
