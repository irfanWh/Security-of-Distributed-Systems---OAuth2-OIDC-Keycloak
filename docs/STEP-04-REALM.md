# Étape 4 — Créer le Realm

Realm : `security-lab`, séparé du `master`. Paramètres déclaratifs :
`keycloak/realm-security-lab.json`, sans identifiants ni secrets.

Après avoir démarré Keycloak avec le compte administrateur :

```bash
python3 scripts/create_realm.py
```

Le script utilise l'API d'administration Keycloak ; il est idempotent
et vérifie que le Realm est actif. Pour observer dans la console :
http://127.0.0.1:8180/admin/.

Ne pas mettre des utilisateurs ou mots de passe dans le JSON public.
