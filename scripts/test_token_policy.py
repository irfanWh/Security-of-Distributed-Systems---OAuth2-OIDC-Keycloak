#!/usr/bin/env python3
"""Verify short-lived access token and one-use refresh token rotation."""
from oauth_client import password_tokens, token_request

code, result = password_tokens()
assert code == 200
assert 80 <= result["expires_in"] <= 90, result["expires_in"]
print("ACCESS_TOKEN_TTL_VERIFIED", result["expires_in"], "seconds")

refresh = result["refresh_token"]
code, updated = token_request({
    "client_id": "postman-lab", "grant_type": "refresh_token", "refresh_token": refresh,
})
assert code == 200 and updated.get("refresh_token"), (code, updated.get("error"))
assert updated["refresh_token"] != refresh
print("REFRESH_TOKEN_ROTATION_VERIFIED")

code, invalid = token_request({
    "client_id": "postman-lab", "grant_type": "refresh_token", "refresh_token": refresh,
})
assert code in (400, 401) and invalid.get("error"), (code, invalid)
print("REUSED_REFRESH_TOKEN_REJECTED", code)
