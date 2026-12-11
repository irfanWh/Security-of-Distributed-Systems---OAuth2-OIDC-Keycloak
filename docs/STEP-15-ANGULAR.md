# Étape 15 — Frontend Angular sécurisé et expérience utilisateur

## Application

**Angular 20**, TypeScript et `keycloak-js` fonctionnent sur
`http://127.0.0.1:4200`. L'interface ne stocke aucun token
dans localStorage. Keycloak conserve les tokens en mémoire pour
cette session navigateur.

Le navigateur utilise **Authorization Code + PKCE S256** via
le client public `angular-spa` du Realm `security-lab`.
Aucun client secret ne se trouve dans le bundle JavaScript.

Le `jwtInterceptor` :

1. renouvelle l'Access Token si sa validité est inférieure à 30 secondes ;
2. ajoute `Authorization: Bearer ...` uniquement aux requêtes de
   `http://127.0.0.1:8889/` ;
3. ne transmet pas les tokens à des domaines externes ni à Keycloak par erreur.

La route `/admin` nécessite `LAB_ADMIN` via un **Angular guard**,
mais la sécurité principale reste la vérification JWT/RBAC **sur chaque
microservice et sur Gateway**.

## Démarrage

Après Keycloak et les microservices :

```bash
cd ~/IdeaProjects/Security-of-Distributed-Systems-OAuth2-OIDC-Keycloak/angular-client
PATH=/opt/homebrew/opt/node@24/bin:$PATH npm ci
PATH=/opt/homebrew/opt/node@24/bin:$PATH npm start -- --host 127.0.0.1 --port 4200
```

Ouvrir http://127.0.0.1:4200/. Le navigateur redirige vers Keycloak 19.

Utiliser les comptes fictifs Keycloak `student.user` et `student.admin`
provisionnés lors de la partie 1. Leurs mots de passe sont uniquement
dans le fichier local `../.env`, **ignoré par Git**.

## Tests réels

```bash
PATH=/opt/homebrew/opt/node@24/bin:$PATH npm run build
PATH=/opt/homebrew/opt/node@24/bin:$PATH npm run e2e
```

Chrome headless / Playwright a vérifié :

- la redirection réelle vers la page de connexion Keycloak ;
- le compte `LAB_USER` : lecture des deux API 200, pas de menu Admin ;
- l'accès direct à `/admin` par LAB_USER : page Accès refusé ;
- le compte `LAB_ADMIN` : accès admin et création d'un client (201) ;
- création d'un produit (201), puis lecture des données créées ;
- le rendu responsive à 390 px de largeur.

Captures réelles :

- `docs/screenshots/step15-keycloak-login.png`
- `docs/screenshots/step15-viewer-dashboard.png`
- `docs/screenshots/step15-admin-creation.png`
- `docs/screenshots/step15-mobile-dashboard.png`

L'interface utilise des polices système, sans charger de police tierce.
Les données clients et produits sont des **démonstrations fictives en mémoire** ;
elles seront perdues au redémarrage des services.
