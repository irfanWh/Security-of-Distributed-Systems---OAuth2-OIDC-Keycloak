# Étape 9A — Authentification avec mot de passe

Le professeur demande un test Postman de `grant_type=password`.

```bash
python3 scripts/test_password_grant.py
```

Postman : importer `postman/security-lab.postman_collection.json`.
Utiliser le fichier `postman/environment.example.json` comme modèle,
puis définir le mot de passe de démonstration uniquement dans votre
environnement Postman **privé et non versionné**.

Ce flux « Direct Access Grants » est historiquement présent dans
Keycloak 19, mais il ne faut **pas** l'utiliser pour Angular.
Pour le navigateur, nous utiliserons Authorization Code + PKCE.

Le test automatique vérifie un token Bearer et un refresh token,
sans jamais les afficher dans les journaux ; un mauvais mot de passe
doit renvoyer HTTP 401.
