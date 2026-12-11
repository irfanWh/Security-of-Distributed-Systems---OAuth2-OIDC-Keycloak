# Étape 9D — Client ID + Client Secret

```bash
python3 scripts/test_client_credentials.py
```

Postman : `grant_type=client_credentials`, `client_id=service-lab`,
`client_secret` lu exclusivement dans l'environnement privé.

Le JWT représente le **service account** de Keycloak, avec rôle
`SERVICE_READ`. Il ne représente **pas** un utilisateur humain ;
on ne doit pas lui attribuer de rôle d'écriture.
Le mot de passe du client ne doit jamais être transmis à Angular.
Le mauvais client secret doit être rejeté en HTTP 401.
