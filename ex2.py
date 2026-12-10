import time
from collections import defaultdict
import requests
from api import BASE_URL, TIMEOUT


def obtenir(route, **filtres):
    rep = requests.get(f'{BASE_URL}/{route}', params=filtres, timeout=TIMEOUT)
    rep.raise_for_status()
    return rep


def taux(finis, total):
    return 100 * finis / total if total else 0


def main():
    print('URL :', obtenir('todos', userId=3, completed='true').url)
    liste = obtenir('todos', userId=5).json()
    finis = sum(t['completed'] for t in liste)
    print('Utilisateur 5 :', finis, 'terminées et', len(liste)-finis, 'non terminées')
    profils = obtenir('users').json()
    debut = time.perf_counter()
    print('Méthode A')
    for profil in profils:
        items = obtenir('todos', userId=profil['id']).json()
        print(profil['name'], f"{taux(sum(t['completed'] for t in items), len(items)):.1f} %")
    duree_a = time.perf_counter() - debut
    debut = time.perf_counter()
    groupes = defaultdict(list)
    for item in obtenir('todos').json():
        groupes[item['userId']].append(item)
    print('Méthode B')
    for profil in profils:
        items = groupes[profil['id']]
        print(profil['name'], f"{taux(sum(t['completed'] for t in items), len(items)):.1f} %")
    duree_b = time.perf_counter() - debut
    print(f'A : {duree_a:.3f}s ; B : {duree_b:.3f}s')
    # A cumule dix allers-retours réseau. B effectue un seul appel et traite les données en mémoire.
    page = obtenir('posts', _limit=10, _page=2)
    print(page.url)
    for article in page.json():
        print(article['id'], article['title'])

if __name__ == '__main__':
    main()
