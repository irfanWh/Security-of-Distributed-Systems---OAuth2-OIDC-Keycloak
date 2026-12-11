#!/usr/bin/env python3
"""Postman step 9A: successful and rejected password authentication."""
from oauth_client import password_tokens, token_request

status, body = password_tokens()
assert status == 200, (status, body.get("error"))
assert body.get("token_type", "").lower() == "bearer"
assert body.get("access_token") and body.get("refresh_token")
assert body.get("expires_in", 0) > 0
print("PASSWORD_GRANT_SUCCESS; bearer access and refresh tokens received privately")

status, body = token_request({
    "grant_type": "password", "client_id": "postman-lab",
    "username": "student.user", "password": "intentionally-invalid-password",
})
assert status == 401 and body.get("error") == "invalid_grant", (status, body.get("error"))
print("PASSWORD_GRANT_WRONG_PASSWORD_REJECTED_401")
