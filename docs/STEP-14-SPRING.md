# Étape 14 — Microservices Spring sécurisés avec Keycloak 19

Cette partie transpose la pratique Postman vers une architecture
Spring Boot 4.2 + Spring Cloud 2026.0.0, Java 21.

## Architecture

| Service | Port localhost | Endpoints |
|---|---:|---|
| customer-service | 8081 | GET /api/customers, POST /api/customers |
| inventory-service | 8082 | GET /api/products, POST /api/products |
| gateway-service | 8889 | Routage des deux familles /api/** |
| Keycloak 19.0.3 | 8180 | Realm security-lab, JWKS et token endpoint |

**Port 8889** : le port 8888 est utilisé par un autre projet Docker
sur le Mac ; aucun processus étranger n'a été arrêté.

Les services n'utilisent pas de session utilisateur ni de mot de passe ;
ils vérifient uniquement les tokens **JWT signés RS256** via JWKS,
l'émetteur exact `iss`, la durée `exp` et l'audience
`aud=security-api`. Cette audience est ajoutée par
`scripts/configure_api_audience.py` aux trois clients.

## Défense en profondeur

Le Gateway **et chaque microservice** utilisent Spring Security Resource
Server. Un appel direct à un microservice reste donc protégé. Aucun
secret client, refresh token ni mot de passe n'est codé dans Java ou Angular.

| Scénario | HTTP attendu |
|---|---|
| Sans access token | 401 |
| JWT invalide ou provenant du realm master | 401 |
| LAB_USER GET | 200 |
| LAB_USER POST | 403 |
| LAB_ADMIN GET/POST | 200/201 |
| SERVICE_READ GET | 200 |
| SERVICE_READ POST | 403 |

Les modèles Customer/Product sont **fictifs** et stockés en mémoire ;
ce TP concerne l'authentification, pas la persistance métier.

## Installation et lancement

```bash
cd ~/IdeaProjects/Security-of-Distributed-Systems-OAuth2-OIDC-Keycloak
python3 scripts/configure_api_audience.py
export JAVA_HOME=$(/usr/libexec/java_home -v 21)
mvn -B -ntp test
```

Lancer dans **trois terminaux** depuis la racine :

```bash
mvn -pl backend/customer-service spring-boot:run
mvn -pl backend/inventory-service spring-boot:run
mvn -pl backend/gateway-service spring-boot:run
```

Swagger UI :
- http://127.0.0.1:8081/swagger-ui/index.html
- http://127.0.0.1:8082/swagger-ui/index.html

Le schéma OpenAPI documente l'authentification HTTP Bearer.
L'utilisateur doit obtenir ses tokens dans Keycloak / Postman ;
ne pas capturer le contenu d'un access token dans une image publiée.

## Tests exécutés sur le Mac

```bash
python3 scripts/verify_spring_security.py
```

**15 vérifications réelles réussies**, y compris contrôle des rôles,
JWT invalide, autorisation machine-à-machine, absence de bypass par
les ports 8081/8082 et préflight CORS autorisé uniquement pour Angular.
Tests unitaires Java : **3 tests de conversion des rôles, 0 échec**.

Captures réelles faites avec Chrome/Playwright :
- `docs/screenshots/step14-swagger-customers-401.png`
- `docs/screenshots/step14-swagger-products-401.png`

Ces captures montrent de vrais tests Swagger renvoyant 401 sans JWT.
Les validations 200/403 ont été effectuées dans un script qui conserve
les tokens **uniquement en mémoire**, sans les écrire dans les images.

## Limites pédagogiques

L'API est liée à localhost uniquement. Keycloak 19 est obsolète ;
cette installation ne doit pas être exposée à Internet ni utilisée pour
des données personnelles réelles. Pour un environnement de production,
choisir une version Keycloak supportée, TLS, rôles/scopes détaillés,
politique de secrets managés et supervision.
