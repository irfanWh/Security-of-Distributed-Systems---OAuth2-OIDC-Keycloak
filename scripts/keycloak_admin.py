"""Small Keycloak 19 Admin REST client; credentials never logged."""
import json
from pathlib import Path
import urllib.error
import urllib.parse
import urllib.request

ROOT = Path(__file__).resolve().parent.parent
BASE = "http://127.0.0.1:8180"
REALM = "security-lab"


def secrets():
    return dict(line.split("=", 1) for line in (ROOT / ".env").read_text().splitlines() if "=" in line)


def request(url, method="GET", value=None, token=None, form=False):
    headers = {"Accept": "application/json"}
    if token:
        headers["Authorization"] = "Bearer " + token
    data = None
    if value is not None:
        if form:
            data = urllib.parse.urlencode(value).encode()
            headers["Content-Type"] = "application/x-www-form-urlencoded"
        else:
            data = json.dumps(value).encode()
            headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            body = resp.read()
            return json.loads(body) if body else {}
    except urllib.error.HTTPError as error:
        # No passwords, JWTs or credential-bearing HTTP bodies in diagnostics.
        raise RuntimeError(f"Keycloak {method} endpoint returned HTTP {error.code}") from None


def admin_token():
    return request(BASE + "/realms/master/protocol/openid-connect/token", "POST", {
        "client_id": "admin-cli", "grant_type": "password",
        "username": "admin", "password": secrets()["KEYCLOAK_ADMIN_PASSWORD"]
    }, form=True)["access_token"]


def admin(method, suffix, value=None):
    return request(BASE + "/admin/realms" + suffix, method, value, admin_token())


def get_clients():
    return admin("GET", "/" + REALM + "/clients")


def client_id(name):
    return next((item["id"] for item in get_clients() if item["clientId"] == name), None)


def get_users():
    return admin("GET", "/" + REALM + "/users?max=200")


def user_id(name):
    return next((item["id"] for item in get_users() if item["username"] == name), None)


if __name__ == "__main__":
    print("Keycloak helper: import from scripts/create_realm.py.")
