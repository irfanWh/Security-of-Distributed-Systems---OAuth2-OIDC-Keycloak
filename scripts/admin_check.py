#!/usr/bin/env python3
"""Verify the bootstrapped master admin without exposing credentials."""
import json
from pathlib import Path
import urllib.parse
import urllib.request

root = Path(__file__).resolve().parent.parent
cfg = dict(line.split("=", 1) for line in (root / ".env").read_text().splitlines() if "=" in line)
base = "http://127.0.0.1:8180"
form = urllib.parse.urlencode({
    "client_id": "admin-cli", "grant_type": "password",
    "username": "admin", "password": cfg["KEYCLOAK_ADMIN_PASSWORD"]
}).encode()
request = urllib.request.Request(base + "/realms/master/protocol/openid-connect/token",
                                 data=form, headers={"Content-Type": "application/x-www-form-urlencoded"})
with urllib.request.urlopen(request, timeout=12) as response:
    token = json.load(response)["access_token"]
request = urllib.request.Request(base + "/admin/realms", headers={"Authorization": "Bearer " + token})
with urllib.request.urlopen(request, timeout=12) as response:
    names = {realm["realm"] for realm in json.load(response)}
assert "master" in names
print("ADMIN_BOOTSTRAP_VERIFIED; master realm accessible; JWT and password not displayed.")
