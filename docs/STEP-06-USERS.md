# Étape 6 — Créer les utilisateurs

```bash
python3 scripts/provision_users.py
```

Deux identités **fictives** sont provisionnées :

- `student.user` — utilisateur de consultation ;
- `student.admin` — utilisateur applicatif avec rôle administrateur (attribué étape 8).

Les mots de passe sont générés localement dans `.env` lors de l'étape 3.
Le script n'imprime ni mots de passe, ni access tokens, et il n'écrase pas
les mots de passe d'utilisateurs déjà créés.

L'administrateur du realm `master` est distinct de ces deux utilisateurs
de démonstration. Ne pas mélanger leurs identités.
