# Étape 5 — Clients Keycloak

```bash
python3 scripts/provision_clients.py
```

Trois clients sont créés et mis à jour de manière reproductible :

| Client | Mode OAuth2 | Sécurité |
|---|---|---|
| `angular-spa` | OIDC public, Authorization Code | PKCE S256, redirections localhost, aucun client secret |
| `postman-lab` | Resource Owner Password Credentials (Direct Access Grant) | Pour le TP seulement ; non recommandé pour navigateur |
| `service-lab` | Confidential Client Credentials | Service account, secret aléatoire dans `.env` |

Le script ne journalise aucun secret. Il utilise le client admin
sur Keycloak local via `scripts/keycloak_admin.py`.
Un client public Angular **ne reçoit jamais de secret**.
