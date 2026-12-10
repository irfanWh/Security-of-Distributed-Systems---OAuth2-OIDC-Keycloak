# Étape 7 — Rôles RBAC dans le Realm

```bash
python3 scripts/provision_roles.py
```

| Rôle | Permission fonctionnelle |
|---|---|
| `LAB_USER` | Consultation des données exposées par l'API |
| `LAB_ADMIN` | Consultation et modification des données |
| `SERVICE_READ` | Consultation machine-à-machine (Client Credentials) |

Les rôles sont des **rôles métier du Realm**, pas des droits
d'administration globale de Keycloak. Le contrôle d'accès sera effectué
dans les microservices Spring à la partie 2, pas seulement dans Angular.
