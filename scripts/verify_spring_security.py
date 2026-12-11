#!/usr/bin/env python3
"""Integration suite: verify real Keycloak JWT and Spring resource servers."""
import json
import urllib.error
import urllib.request
from keycloak_admin import admin_token, secrets
from oauth_client import password_tokens, token_request

GATEWAY = "http://127.0.0.1:8889"


def call(port, path, method="GET", token=None, payload=None, headers=None):
    body = json.dumps(payload).encode() if payload is not None else None
    outgoing = {"Content-Type": "application/json", **(headers or {})}
    if token is not None:
        outgoing["Authorization"] = "Bearer " + token
    request = urllib.request.Request(
        f"http://127.0.0.1:{port}" + path,
        data=body, method=method, headers=outgoing,
    )
    try:
        with urllib.request.urlopen(request, timeout=12) as result:
            return result.status, dict(result.headers), result.read(500)
    except urllib.error.HTTPError as exc:
        return exc.code, dict(exc.headers), exc.read(500)


user_status, normal = password_tokens("student.user")
admin_status, privileged = password_tokens("student.admin")
service_status, machine = token_request({
    "grant_type": "client_credentials", "client_id": "service-lab",
    "client_secret": secrets()["SECURITY_LAB_CLIENT_SECRET"],
})
assert (user_status, admin_status, service_status) == (200, 200, 200)
viewer, operator, service = (
    normal["access_token"], privileged["access_token"], machine["access_token"]
)

checks = [
    ("anonymous customers", 8889, "/api/customers", "GET", None, None, 401),
    ("anonymous products", 8889, "/api/products", "GET", None, None, 401),
    ("invalid jwt", 8889, "/api/customers", "GET", "invalid.jwt.example", None, 401),
    ("refresh token is not an API access token", 8889, "/api/customers", "GET",
        normal["refresh_token"], None, 401),
    ("tampered JWT rejected", 8889, "/api/customers", "GET",
        viewer.split(".")[0] + "." + viewer.split(".")[1] + ".invalidsignature", None, 401),
    ("viewer customers", 8889, "/api/customers", "GET", viewer, None, 200),
    ("viewer products", 8889, "/api/products", "GET", viewer, None, 200),
    ("viewer cannot create", 8889, "/api/customers", "POST", viewer,
        {"name": "Denied", "city": "Test"}, 403),
    ("admin creates customer", 8889, "/api/customers", "POST", operator,
        {"name": "Authorized Demo", "city": "Casablanca"}, 201),
    ("admin creates product", 8889, "/api/products", "POST", operator,
        {"name": "Demo Product", "price": 129.50}, 201),
    ("machine can read", 8889, "/api/customers", "GET", service, None, 200),
    ("machine cannot write", 8889, "/api/products", "POST", service,
        {"name": "Denied", "price": 20}, 403),
    ("direct customer no JWT", 8081, "/api/customers", "GET", None, None, 401),
    ("direct inventory no JWT", 8082, "/api/products", "GET", None, None, 401),
    ("direct inventory USER writes", 8082, "/api/products", "POST", viewer,
        {"name": "Denied", "price": 20}, 403),
    ("master realm token rejected", 8889, "/api/customers", "GET",
        admin_token(), None, 401),
    ("admin invalid customer rejected", 8889, "/api/customers", "POST", operator,
        {"name": "", "city": "Test"}, 400),
    ("admin invalid product rejected", 8889, "/api/products", "POST", operator,
        {"name": "Invalid", "price": -1}, 400),
    ("direct customer USER writes", 8081, "/api/customers", "POST", viewer,
        {"name": "Denied", "city": "Test"}, 403),
    ("direct inventory machine writes", 8082, "/api/products", "POST", service,
        {"name": "Denied", "price": 20}, 403),
    ("unsupported method blocked", 8889, "/api/customers", "DELETE", operator, None, 403),
]

for label, port, path, method, token, payload, expected in checks:
    code, headers, body = call(port, path, method, token, payload)
    assert code == expected, f"{label}: got {code}, expected {expected}, body {body[:200]!r}"
    print("PASS", label, "HTTP", code)

code, headers, body = call(8889, "/api/customers", "OPTIONS", headers={
    "Origin": "http://127.0.0.1:4200",
    "Access-Control-Request-Method": "GET",
    "Access-Control-Request-Headers": "authorization",
})
assert code in (200, 204), (code, body)
assert headers.get("Access-Control-Allow-Origin") == "http://127.0.0.1:4200", headers
print("PASS cross-origin preflight", code)
code, headers, _ = call(8889, "/api/customers", "OPTIONS", headers={
    "Origin": "http://untrusted.example",
    "Access-Control-Request-Method": "GET",
    "Access-Control-Request-Headers": "authorization",
})
assert code == 403 and not headers.get("Access-Control-Allow-Origin"), code
print("PASS untrusted cross-origin preflight rejected", code)
print("SPRING_SECURITY_E2E_ALL_CHECKS_PASSED")
