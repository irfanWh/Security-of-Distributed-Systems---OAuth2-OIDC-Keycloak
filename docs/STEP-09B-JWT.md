# Étape 9B — Examiner Access Token et Refresh Token

```bash
python3 scripts/inspect_jwt_claims.py
```

Contrôler dans Postman, sans copier les vrais tokens dans le dépôt :
`alg`, `kid`, `typ`, `iss`, `sub`, `aud`, `azp`,
`scope`, `iat`, `exp`, `realm_access.roles` lorsque présents.

Keycloak 19 génère ici un Access Token signé en **RS256** et un Refresh Token signé en **HS256**. La forme des tokens doit être observée et non supposée identique.

**Important :** décoder base64url n'est **pas** vérifier la signature.
Le script ne présente que les noms des claims, quelques métadonnées non
sensibles et les durées ; il n'imprime ni JWT ni identifiants secrets.
Spring Resource Server effectuera la validation cryptographique JWT.

Tester que `LAB_USER` se trouve dans l'Access Token de
`student.user`. Le Refresh Token ne doit pas être envoyé aux API métier.
