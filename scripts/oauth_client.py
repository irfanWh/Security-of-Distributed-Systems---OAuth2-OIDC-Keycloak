"""Minimal local OAuth2 integration client (never displays JWT or passwords)."""
import json
import urllib.error
import urllib.parse
import urllib.request
from keycloak_admin import BASE, REALM, secrets


def token_request(params):
    data = urllib.parse.urlencode(params).encode()
    req = urllib.request.Request(
        BASE + "/realms/" + REALM + "/protocol/openid-connect/token",
        data=data, headers={"Content-Type": "application/x-www-form-urlencoded"},
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as response:
            return response.status, json.load(response)
    except urllib.error.HTTPError as exception:
        # OAuth protocol error is safe only if stripped of any token values.
        raw = exception.read()
        try:
            body = json.loads(raw)
            return exception.code, {"error": body.get("error", "unknown_error")}
        except (ValueError, TypeError):
            return exception.code, {"error": "non_json_error"}


def password_tokens(username="student.user"):
    config = secrets()
    password = config["SECURITY_LAB_ADMIN_PASSWORD"] if username == "student.admin" else config["SECURITY_LAB_USER_PASSWORD"]
    return token_request({
        "grant_type": "password", "client_id": "postman-lab",
        "username": username, "password": password,
    })
