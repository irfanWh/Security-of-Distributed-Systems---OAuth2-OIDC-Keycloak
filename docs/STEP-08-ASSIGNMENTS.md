# Étape 8 — Affecter les rôles

```bash
python3 scripts/assign_roles.py
```

Les attributions sont vérifiées via l'API Keycloak :

- `student.user` → `LAB_USER`
- `student.admin` → `LAB_ADMIN`
- compte de service du client `service-lab` → `SERVICE_READ`

Le compte `student.admin` est administrateur de **l'application du TP**,
pas un administrateur de la console Keycloak.
Le service account ne reçoit pas de droits d'écriture.
