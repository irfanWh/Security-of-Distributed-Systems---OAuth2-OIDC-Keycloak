#!/usr/bin/env python3
"""9C — refresh tokens are exchanged only at the token endpoint."""
from oauth_client import password_tokens, token_request

code, issued = password_tokens()
assert code == 200
code, renewed = token_request({
    "client_id": "postman-lab", "grant_type": "refresh_token",
    "refresh_token": issued["refresh_token"],
})
assert code == 200 and renewed.get("access_token") and renewed.get("refresh_token"), (code, renewed.get("error"))
assert renewed["token_type"].lower() == "bearer"
print("REFRESH_GRANT_SUCCESS; new access and refresh token returned privately")

code, invalid = token_request({
    "client_id": "postman-lab", "grant_type": "refresh_token",
    "refresh_token": "intentionally-invalid-refresh-token",
})
assert code in (400, 401) and invalid.get("error"), (code, invalid)
print("INVALID_REFRESH_TOKEN_REJECTED", code)
