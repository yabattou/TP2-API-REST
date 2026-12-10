import requests
from api import BASE_URL, TIMEOUT

HEADERS = {'Content-Type': 'application/json; charset=UTF-8'}


def envoyer(methode, route, contenu=None):
    rep = requests.request(methode, BASE_URL + route, json=contenu,
                           headers=HEADERS, timeout=TIMEOUT)
    rep.raise_for_status()
    print(methode, rep.status_code, rep.json())
    return rep


def main():
    article = {'title': 'Découverte REST', 'body': 'Un article de test', 'userId': 1}
    creation = envoyer('POST', '/posts', article)
    print('ID attribué :', creation.json()['id'])
    # 201 indique une création, contrairement à 200 qui indique un succès général.
    print('Content-Type :', creation.request.headers['Content-Type'])
    envoyer('PUT', '/posts/1', dict(article, id=1))
    changement = {'title': 'Titre actualisé'}
    remplacement = envoyer('PUT', '/posts/1', changement)
    modification = envoyer('PATCH', '/posts/1', changement)
    print('Champs absents du PUT :', sorted(modification.json().keys() - remplacement.json().keys()))
    # PUT remplace la ressource ; PATCH conserve les champs non transmis.
    envoyer('DELETE', '/posts/1')
    # Les écritures sont simulées, elles ne sont pas persistées.

if __name__ == '__main__':
    main()
