#!/usr/bin/env python3
"""Generate once-only private credentials; never print or commit them."""
from pathlib import Path
import os
import secrets

root = Path(__file__).resolve().parent.parent
env = root / ".env"
if env.exists():
    if env.is_symlink() or not env.is_file():
        raise SystemExit("Expected a regular local .env file")
    env.chmod(0o600)
    print("Private .env already exists; preserving all credentials.")
else:
    passwords = {
        "KEYCLOAK_ADMIN_PASSWORD": secrets.token_urlsafe(32),
        "SECURITY_LAB_USER_PASSWORD": secrets.token_urlsafe(28),
        "SECURITY_LAB_ADMIN_PASSWORD": secrets.token_urlsafe(28),
        "SECURITY_LAB_CLIENT_SECRET": secrets.token_urlsafe(40),
    }
    descriptor = os.open(env, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    with os.fdopen(descriptor, "w") as handle:
        for key, value in passwords.items():
            handle.write(f"{key}={value}\n")
    print(".env generated with strong random secrets; permissions 600, Git-ignored.")
