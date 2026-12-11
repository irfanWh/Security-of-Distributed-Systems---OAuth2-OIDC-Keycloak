# TP — Security of Distributed Systems / OAuth2 OIDC Keycloak

TP ENSET : Keycloak **19.0.3** (laboratoire local), tests Postman des
protocoles OAuth2/OIDC, puis microservices Spring et frontend Angular.

Les tâches sont réalisées **progressivement** avec un commit/push Git
séparé par étape. Le commit initial du projet IntelliJ est préservé.

La partie 1 utilise des comptes et identifiants de démonstration et aucun
token ou secret ne doit être versionné. Une interface sécurisée pour navigateur
devra utiliser Authorization Code + **PKCE** et non le flux Password Grant.
Le flux Password Grant sera utilisé uniquement dans Postman selon les consignes.

Docker Compose sélectionne automatiquement l’image adaptée à l’architecture du moteur Docker (ARM64 ou AMD64).

Le TP Keycloak 19 est local : cette version n'est plus corrigée en sécurité.
Ne jamais exposer ses ports sur Internet.

Voir [installation](docs/STEP-01-INSTALL.md).

## Partie 2 — Spring Security et architecture distribuée

Après les **13 étapes Keycloak/Postman**, trois modules Java sont présents
dans `backend/` : `customer-service` (8081), `inventory-service` (8082)
et `gateway-service` (8889). Le port Gateway 8889 évite de perturber
un autre projet déjà actif sur le Mac.

Pour configurer l'audience Keycloak et démarrer les services, suivre
[le guide Spring sécurisé](docs/STEP-14-SPRING.md).

`mvn test` compile les trois modules. Le script
`python3 scripts/verify_spring_security.py` teste les HTTP 401, 403,
200 et 201 avec les tokens réels de Keycloak. Aucun JWT n'est versionné.

## Angular 20 — authentification navigateur avec PKCE

Le dossier `angular-client/` contient une application responsive avec
connexion Keycloak, lecture des données, navigation par rôle et formulaires
d'administration protégés par RBAC. Son code utilise
**Authorization Code + PKCE S256**, pas le Password Grant du TP Postman.

```bash
cd angular-client
PATH=/opt/homebrew/opt/node@24/bin:$PATH npm ci
PATH=/opt/homebrew/opt/node@24/bin:$PATH npm start -- --host 127.0.0.1 --port 4200
```

Voir [l'étape Angular](docs/STEP-15-ANGULAR.md) et les captures Playwright.

## Livraison finale — 16 étapes et tests de sécurité

Les scripts reproductibles sont `scripts/run-lab.sh` (démarrage local)
et `scripts/verify-lab.sh` (suite complète des tests) ; le rapport
de vérification est [docs/STEP-16-FINAL-VALIDATION.md](docs/STEP-16-FINAL-VALIDATION.md).

Les captures de référence sont conservées dans `docs/screenshots/`. Les nouvelles captures des tests sont générées dans `angular-client/test-results/screenshots/` (ignoré par Git).

Un pipeline GitHub Actions dédié se trouve dans
[.github/workflows/security-lab.yml](.github/workflows/security-lab.yml).
Il exécute les scénarios avec identifiants temporaires générés par le
runner, sans publier de secret. La réussite du pipeline doit être
contrôlée séparément dans l'onglet Actions de GitHub.

L'interface d'administration Keycloak 19 utilise une configuration
explicite `post.logout.redirect.uris` permettant à Angular de terminer
la session et revenir à la page de connexion sans erreur « Invalid redirect uri ».
