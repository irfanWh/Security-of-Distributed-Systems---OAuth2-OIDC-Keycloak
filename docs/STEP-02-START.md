# Étape 2 — Démarrer Keycloak 19

Le serveur d'identité est démarré en mode développement local, via
`docker compose`, sur **http://127.0.0.1:8180** (port 8080 dans le conteneur).

```bash
bash scripts/start-keycloak.sh
```

Le script vérifie ensuite le document OIDC public
`/realms/master/.well-known/openid-configuration`. Le volume
`keycloak_data` évite de perdre les changements de configuration au redémarrage.

Le compte administrateur n'est pas inclus en clair dans Git ;
son initialisation est documentée à l'étape 3. Le mode `start-dev`
est limité à l'ordinateur local et n'est pas adapté à la production.
