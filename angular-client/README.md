# AuthLab — Angular 20 + Keycloak 19

Interface du TP ENSET avec authentification OpenID Connect.
**Angular SPA** = client public + Authorization Code / PKCE S256 ;
aucun secret client dans Angular.

```bash
PATH=/opt/homebrew/opt/node@24/bin:$PATH npm ci
PATH=/opt/homebrew/opt/node@24/bin:$PATH npm start -- --host 127.0.0.1 --port 4200
```

- Keycloak local : http://127.0.0.1:8180
- Gateway : http://127.0.0.1:8889
- Frontend : http://127.0.0.1:4200

Les requêtes vers Gateway embarquent le Bearer JWT via l'interceptor,
avec renouvellement automatique avant expiration. Les autorisations
sont vérifiées côté Spring, indépendamment du guard Angular.

Tests :

```bash
PATH=/opt/homebrew/opt/node@24/bin:$PATH npm run build
PATH=/opt/homebrew/opt/node@24/bin:$PATH npm run e2e
```

Le test navigateur requiert Google Chrome sur le Mac, Keycloak,
les microservices et le fichier local `../.env` généré via
`python3 scripts/setup-local-secrets.py`.

Voir `../docs/STEP-15-ANGULAR.md` pour les détails et les captures.
