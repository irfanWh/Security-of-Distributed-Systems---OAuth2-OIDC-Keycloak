#!/usr/bin/env python3
"""Check a local Keycloak OIDC discovery endpoint; no credentials needed."""
import json
import http.client
import os
import time
import urllib.error
import urllib.request

URL = os.environ.get("KEYCLOAK_URL", "http://127.0.0.1:8180")
target = URL.rstrip("/") + "/realms/master/.well-known/openid-configuration"
for index in range(100):
    try:
        with urllib.request.urlopen(target, timeout=4) as response:
            metadata = json.load(response)
            if metadata.get("issuer", "").endswith("/realms/master"):
                print("KEYCLOAK_READY", metadata["issuer"])
                break
    except (urllib.error.URLError, ValueError, TimeoutError, ConnectionError, http.client.HTTPException):
        time.sleep(2)
else:
    raise SystemExit("Keycloak OIDC discovery unavailable; inspect docker compose logs")
