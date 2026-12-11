# Étape 16 — Revue d'intégration, preuves et CI

## Objet de la validation

Livraison finale du TP « Security of Distributed Systems / OAuth2 OIDC
Keycloak ». Les 16 étapes sont réparties en commits Git distincts,
chacun poussé sur `main` après sa validation.

La première partie reproduit l'exercice Keycloak 19 et Postman.
La deuxième partie est une application pédagogique Spring–Angular avec
authentification réelle et autorisations vérifiées par chaque service.
Les détails d'implémentation suivent les objectifs écrits du professeur ;
une reproduction *minute par minute* des vidéos n'est pas garantie.

## Architecture finalisée

```text
Utilisateurs fictifs LAB_USER et LAB_ADMIN
            |
Angular 20 (127.0.0.1:4200) -- Auth Code + PKCE S256
            |
Keycloak 19.0.3 (127.0.0.1:8180) -- Realm security-lab
            |
Access Token JWT RS256, exp, iss, aud=security-api, rôles
            |
Spring Cloud Gateway (127.0.0.1:8889)
            |
       +----+-----+
       |          |
Customer API   Inventory API
 :8081           :8082
Spring Security JWT/RBAC (contrôles répétés au backend)
```

Le client `service-lab` représente une application machine-à-machine,
avec secret stocké uniquement localement et accès `SERVICE_READ`.
Le client `postman-lab` est réservé au test du flux Password Grant.
L'application Angular ne reçoit **aucun client secret**.

## Démarrage reproductible sur le Mac

Préparer Docker Desktop, Java 21, Node.js 24 et Maven.

```bash
cd ~/IdeaProjects/Security-of-Distributed-Systems-OAuth2-OIDC-Keycloak
bash scripts/run-lab.sh
```

Ce script réalise de façon idempotente :
1. création du fichier privé `.env` avec mots de passe aléatoires ;
2. démarrage de Keycloak 19 en conteneur local ;
3. création/validation du Realm, des trois clients, des utilisateurs et rôles ;
4. configuration de l'audience `security-api` et de la rotation des tokens ;
5. compilation Maven et démarrage des trois services Spring ;
6. lancement d'Angular sur le port 4200.

Les services déjà opérationnels et appartenant à **ce dépôt** ne sont pas
relancés. Si un port appartient à un autre projet, le script échoue plutôt
que de tuer le processus étranger. Les logs des nouveaux services lancés
par le script sont dans `.run/`, ignoré par Git.

**Les URL locales** :
- Angular : http://127.0.0.1:4200
- Keycloak admin : http://127.0.0.1:8180/admin/
- Gateway : http://127.0.0.1:8889
- Swagger Customer : http://127.0.0.1:8081/swagger-ui/index.html
- Swagger Inventory : http://127.0.0.1:8082/swagger-ui/index.html

Les mots de passe du compte `admin` Keycloak, de `student.user` et
`student.admin` sont présents dans `.env` **uniquement sur le Mac**.
Ne jamais les copier dans un commit, une capture ou un fichier partagé.

## Suite de vérifications de bout en bout

```bash
bash scripts/verify-lab.sh
```

La commande exécute :
- `mvn -B -ntp clean verify` pour tous les modules Java ;
- cinq scénarios des flux OAuth2 et inspection des claims JWT ;
- vérifications HTTP des accès 401/403/200/201, protection directe
  des microservices, audience JWT et refus des tokens malformés ;
- `npm run build` (Angular production) ;
- `npm run e2e` dans Google Chrome via Playwright :
  connexion Keycloak, rôle VIEWER, interdiction de la route admin,
  création autorisée avec ADMIN, rendu mobile, **déconnexion Keycloak**
  puis retour à l'écran de connexion.

Ces scripts n'affichent aucun mot de passe, access token ou refresh token
en sortie. Le test du mauvais secret et les requêtes d'accès non autorisées
ne contiennent aucune donnée réelle.

## Captures réellement obtenues

- `docs/screenshots/step14-swagger-customers-401.png` :
  API Customer dans Swagger UI, HTTP 401 anonyme.
- `docs/screenshots/step14-swagger-products-401.png` :
  API Inventory dans Swagger UI, HTTP 401 anonyme.
- `docs/screenshots/step15-keycloak-login.png` :
  formulaire de connexion Keycloak 19.
- `docs/screenshots/step15-viewer-dashboard.png` :
  utilisateur LAB_USER et deux microservices.
- `docs/screenshots/step15-admin-creation.png` :
  formulaire administrateur, création via JWT.
- `docs/screenshots/step15-mobile-dashboard.png` :
  interface responsive.
- `docs/screenshots/step16-logout-login-required.png` :
  retour à l'authentification après logout.

Captures depuis Chrome/Playwright, données purement fictives.
Les nouvelles exécutions écrivent dans `angular-client/test-results/screenshots/` sans modifier les preuves versionnées.
Les scénarios JWT et rôles sont vérifiés par des scripts qui
ne publient pas de vrais tokens dans les captures.

## Pipeline GitHub Actions

`.github/workflows/security-lab.yml` déclenche les vérifications
sur les pushs et pull requests à destination de `main`.

Le runner utilise Linux **amd64**, Java 21, Node 24, une image Keycloak
19.0.3 spécifique au TP, des mots de passe temporaires générés
localement, Maven, Angular, appels d'intégration et Playwright Chrome.
Les captures générées sont téléchargées comme artifacts temporaires
en cas de succès. Les fichiers de secrets sont nettoyés à la fin.

**La réussite locale des tests ne prouve pas automatiquement que le
workflow a réussi sur GitHub.** Vérifier l'onglet Actions après le push.
Le premier passage sur GitHub peut nécessiter une correction du runner
ou des versions d'outils selon son environnement.

## Risques résiduels et limitations

Ce projet est un **laboratoire local**, pas un produit sécurisé en production :

- **Keycloak 19.0.3 est obsolète** et exécuté en mode `start-dev`.
  Ne jamais publier ses ports sur Internet.
- Les communications HTTP sont sur la boucle locale ; la production
  demanderait HTTPS/TLS, protection des secrets et mise à jour de Keycloak.
- Le Password Grant est utilisé uniquement pour suivre l'exercice
  Postman, pas pour le navigateur ; Angular utilise PKCE.
- Les exemples Customer/Product utilisent un stockage **en mémoire** :
  les données ne résistent pas au redémarrage d'un microservice.
- Les rôles sont simples et les tests couvrent ce périmètre pédagogique,
  pas tous les scénarios d'une entreprise (MFA, rotation de clés, révocation
  instantanée des access tokens, monitoring et audit approfondi).
- Le rôle dans Angular ne constitue pas une frontière de sécurité :
  Gateway et microservices vérifient indépendamment le JWT.
- Un token expiré est refusé côté serveur, même si le frontend le conserve.

## Revue avant remise — 11 décembre 2026

Une nouvelle exécution complète de `scripts/verify-lab.sh` a réussi après
correction de la gestion des erreurs de validation Spring : les requêtes
ADMIN invalides renvoient HTTP 400 (et non 403). Seuls les dispatches
internes ERROR sont autorisés ; les règles RBAC des API restent identiques.

La revue ajoute également des tests de refus des écritures directes et
des origines CORS non autorisées, corrige l'attente Playwright du produit
créé, isole les nouvelles captures des preuves versionnées, et rend
Docker Compose indépendant de l'architecture du poste.

Résultats locaux : 3 tests unitaires Java, 23 contrôles HTTP d'intégration,
6 scénarios navigateur, compilation Angular et tests des flux OAuth2
réussis. `npm audit --omit=dev` n'a signalé aucune vulnérabilité dans les
dépendances frontend de production lors de cette vérification. Cela ne
constitue pas un audit exhaustif de sécurité de Keycloak ou du backend.
