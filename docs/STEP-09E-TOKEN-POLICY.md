# Étape 9E — Durées de validité des tokens

```bash
python3 scripts/configure_token_policy.py
python3 scripts/test_token_policy.py
```

Politique de démonstration appliquée au Realm `security-lab` :
Access Token **90 secondes**, session inactive **1200 secondes**,
Refresh Token rotation activée, réutilisation maximale **0**.

Tester dans Postman un nouvel access token (`expires_in`),
le renouvellement via `refresh_token` et le refus de l'ancien
refresh token après rotation. Les tokens ne sont jamais
journalisés ni versionnés.

La valeur `exp` du JWT exprime une date Unix en secondes,
et `iat` est sa date d'émission. Modifier une durée de token
ne remplace pas la politique des sessions ni les clés de signature.
