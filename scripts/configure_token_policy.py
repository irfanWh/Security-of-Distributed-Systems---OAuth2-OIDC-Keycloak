#!/usr/bin/env python3
"""Apply Keycloak 19 access/refresh token policy in the isolated lab."""
from keycloak_admin import REALM, admin

config = admin("GET", "/" + REALM)
config.update({
    "accessTokenLifespan": 90,
    "ssoSessionIdleTimeout": 1200,
    "ssoSessionMaxLifespan": 3600,
    "revokeRefreshToken": True,
    "refreshTokenMaxReuse": 0,
})
admin("PUT", "/" + REALM, config)
verified = admin("GET", "/" + REALM)
assert verified["accessTokenLifespan"] == 90
assert verified["ssoSessionIdleTimeout"] == 1200
assert verified["revokeRefreshToken"] is True
print("KEYCLOAK_TOKEN_POLICY_APPLIED: access=90s idle-session=1200s rotate-refresh=true")
