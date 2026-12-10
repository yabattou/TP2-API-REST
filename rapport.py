import csv
import json
from collections import Counter
import api

COLONNES = ['id', 'nom', 'ville', 'articles', 'commentaires_recus', 'taches', 'taux_termine', 'albums']


def main():
    try:
        # Cinq routes, une tentative chacune : la limite de six appels est respectée.
        users, posts, comments, todos, albums = [api.get_ressource(route, 1) for route in
                                                ('users', 'posts', 'comments', 'todos', 'albums')]
    except api.APIIndisponible as err:
        print('Rapport impossible :', err)
        return 1
    auteurs = {p['id']: p['userId'] for p in posts}
    articles = Counter(auteurs.values())
    recus = Counter(auteurs[c['postId']] for c in comments if c['postId'] in auteurs)
    taches = Counter(t['userId'] for t in todos)
    terminees = Counter(t['userId'] for t in todos if t['completed'])
    collections = Counter(a['userId'] for a in albums)
    resultats = []
    for user in users:
        uid = user['id']
        total = taches[uid]
        resultats.append(dict(id=uid, nom=user['name'], ville=user['address']['city'],
                              articles=articles[uid], commentaires_recus=recus[uid],
                              taches=total, taux_termine=round(100*terminees[uid]/total, 1) if total else 0,
                              albums=collections[uid]))
    resultats.sort(key=lambda r: r['commentaires_recus'], reverse=True)
    with open('rapport.csv', 'w', newline='', encoding='utf-8') as fichier:
        writer = csv.DictWriter(fichier, fieldnames=COLONNES)
        writer.writeheader()
        writer.writerows(resultats)
    with open('rapport.json', 'w', encoding='utf-8') as fichier:
        json.dump(resultats, fichier, indent=4, ensure_ascii=False)
    # Score d'activité choisi : articles + commentaires reçus + tâches terminées + albums.
    if resultats:
        actif = max(resultats, key=lambda r: r['articles'] + r['commentaires_recus'] + terminees[r['id']] + r['albums'])
        print('Utilisateur le plus actif :', actif['nom'])
        print(f"Taux moyen : {sum(r['taux_termine'] for r in resultats)/len(resultats):.1f} %")
    print('Requêtes HTTP :', api.nb_requetes)
    print('Rapport CSV et JSON générés.')
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
