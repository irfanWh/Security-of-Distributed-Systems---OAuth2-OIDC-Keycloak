#!/usr/bin/env python3
"""Decode (NOT trust/verify) JWT claims; never print token values."""
import base64
import datetime as dt
import json
from oauth_client import password_tokens


def decode_without_verification(token):
    parts = token.split(".")
    if len(parts) != 3:
        raise AssertionError("Token must have three compact JWT segments")
    def parse(segment):
        return json.loads(base64.urlsafe_b64decode(segment + "=" * (-len(segment) % 4)))
    return parse(parts[0]), parse(parts[1])


status, tokens = password_tokens()
assert status == 200
for label in ("access_token", "refresh_token"):
    header, claims = decode_without_verification(tokens[label])
    expected_algorithm = "RS256" if label == "access_token" else "HS256"
    assert header["alg"] == expected_algorithm and header.get("kid"), label
    assert claims["iss"].endswith("/realms/security-lab")
    assert claims["exp"] > claims["iat"]
    print(label.upper(), "algorithm", header["alg"], "type", claims.get("typ"),
          "audience", claims.get("aud"), "client", claims.get("azp"),
          "lifetime_seconds", claims["exp"] - claims["iat"])
    print(label.upper(), "claim_names", ",".join(sorted(claims)))
    if label == "access_token":
        assert "LAB_USER" in claims.get("realm_access", {}).get("roles", [])
        assert claims.get("preferred_username") == "student.user"
        print("ACCESS_TOKEN_RBAC_CLAIM_VERIFIED")
print("JWT_CLAIMS_INSPECTION_DONE: payload decoding does not verify cryptographic signatures.")
