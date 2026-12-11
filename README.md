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
