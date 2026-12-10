# Étape 1 — Installer Keycloak 19 pour le TP

L'enseignant utilise Keycloak **19**. Ce dépôt fixe l'image à
`quay.io/keycloak/keycloak:19.0.3`, sans utiliser le tag mutable `latest`.

1. Démarrer Docker Desktop.
2. Vérifier que `docker info` fonctionne.
3. Exécuter `docker pull quay.io/keycloak/keycloak:19.0.3`.
4. Vérifier l'image : `docker image inspect quay.io/keycloak/keycloak:19.0.3`.

**Note de sécurité :** Keycloak 19 n'est plus une version maintenue.
Utiliser uniquement sur localhost pour la reproduction du TP.
Aucune authentification de production ni donnée personnelle réelle.
