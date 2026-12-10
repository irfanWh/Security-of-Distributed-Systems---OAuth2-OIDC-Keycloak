# TP — Security of Distributed Systems / OAuth2 OIDC Keycloak

TP ENSET : Keycloak **19.0.3** (laboratoire local), tests Postman des
protocoles OAuth2/OIDC, puis microservices Spring et frontend Angular.

Les tâches sont réalisées **progressivement** avec un commit/push Git
séparé par étape. Le commit initial du projet IntelliJ est préservé.

La partie 1 utilise des comptes et identifiants de démonstration et aucun
token ou secret ne doit être versionné. Une interface sécurisée pour navigateur
devra utiliser Authorization Code + **PKCE** et non le flux Password Grant.
Le flux Password Grant sera utilisé uniquement dans Postman selon les consignes.

Le TP Keycloak 19 est local : cette version n'est plus corrigée en sécurité.
Ne jamais exposer ses ports sur Internet.

Voir [installation](docs/STEP-01-INSTALL.md).
