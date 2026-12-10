# Étape 3 — Administrateur Keycloak 19

Créer un compte admin **avec un mot de passe local aléatoire** (jamais dans Git).

```bash
python3 scripts/setup-local-secrets.py
docker compose up -d --force-recreate keycloak
python3 scripts/wait_keycloak.py
python3 scripts/admin_check.py
```

La configuration du service déclare `KEYCLOAK_ADMIN=admin` et lit
`KEYCLOAK_ADMIN_PASSWORD` dans `.env` via Docker Compose.

Console : http://127.0.0.1:8180/admin/ (utilisateur `admin`).
Le fichier `.env` est ignoré par Git (mode 600), et le script
d'administration ne journalise aucun mot de passe ou JWT.

**Ne pas mettre de vrais identifiants dans la documentation ou les captures.**
