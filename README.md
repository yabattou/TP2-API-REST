# TP 2 — Scripter avec une API REST

Scripts Python utilisant JSONPlaceholder, sans clé API.

## Installation et exécution

```bash
python -m pip install -r requirements.txt
python ex1.py
python ex2.py
python ex3.py
python ex4.py
python ex5.py
python ex6.py
```

L'exercice 6 peut également être lancé avec `python rapport.py`. Il produit `rapport.csv` et `rapport.json`.

## Exercices

- Ex1 : GET, lecture JSON et liste des utilisateurs.
- Ex2 : filtrage, pagination, comparaison de 10 appels et d'un seul appel.
- Ex3 : jointures entre utilisateurs, articles et commentaires (3 appels).
- Ex4 : POST, PUT, PATCH, DELETE et client `blog.py`. Les écritures sont simulées.
- Ex5 : gestion des erreurs et nouvelles tentatives.
- Ex6 : rapport d'activité (5 appels au maximum, arrêt en cas d'échec).

## Exercice 2 : performances

La première méthode cumule les allers-retours HTTP de chaque utilisateur. La seconde télécharge toutes les tâches en une requête et les regroupe en mémoire, ce qui réduit généralement le temps réseau. Les durées sont mesurées à chaque exécution.

## Exercice 4 : écritures

POST renvoie normalement 201 Created, car il simule une création. Un PUT avec seulement le titre remplace la ressource et ne conserve pas body et userId, alors que PATCH modifie uniquement le titre. Les résultats ne sont pas persistés par JSONPlaceholder.

```bash
python blog.py lire 5
python blog.py creer "Titre" "Contenu"
python blog.py modifier 5 "Nouveau titre"
python blog.py supprimer 5
```

## Exercice 5 : tableau des erreurs

| Situation | Exception ou code | Réaction |
|---|---|---|
| Ressource introuvable | 404 / HTTPError | Message, None, aucun nouvel essai |
| Serveur injoignable | ConnectionError | Nouvelles tentatives puis None |
| Réponse trop lente | Timeout | Nouvelles tentatives puis None |
| Erreur serveur | 5xx | Nouvelles tentatives puis None |

Avec trois tentatives au total, les deux attentes sont de 1 et 2 secondes. Avec une quatrième tentative, la troisième attente serait de 4 secondes. Le délai normal de chaque requête est de 2 secondes ; le test de timeout emploie volontairement un délai inférieur.

## Exercice 6 : rapport

Les résultats sont triés par commentaires reçus décroissants. En cas d'égalité, l'ordre initial des utilisateurs est conservé. Le score d'activité retenu est la somme des articles, commentaires reçus, tâches terminées et albums. Ce choix est une convention, le sujet ne définit pas de score. Le rapport limite les appels à une tentative par route afin de respecter strictement le budget HTTP, même en cas de panne.
