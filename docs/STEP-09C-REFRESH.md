# Étape 9C — Refresh Token

```bash
python3 scripts/test_refresh_token.py
```

Dans Postman, récupérer un Refresh Token depuis le premier appel,
puis renseigner **uniquement dans l'environnement privé** la
variable `refresh_token`. Faire une requête POST au même endpoint de
token, avec `grant_type=refresh_token` et `client_id=postman-lab`.

Le token de rafraîchissement sert uniquement à récupérer de nouveaux tokens,
**pas** à appeler un microservice. Le test automatisé confirme aussi
que Keycloak refuse un refresh token invalide.
