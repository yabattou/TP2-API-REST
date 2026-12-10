import argparse
import requests
from api import BASE_URL, TIMEOUT
from ex4 import HEADERS


def main():
    parser = argparse.ArgumentParser(description='Client du blog REST')
    commandes = parser.add_subparsers(dest='action', required=True)
    for action in ('lire', 'modifier', 'supprimer'):
        sous = commandes.add_parser(action)
        sous.add_argument('id', type=int)
        if action == 'modifier':
            sous.add_argument('titre')
    creer = commandes.add_parser('creer')
    creer.add_argument('titre')
    creer.add_argument('contenu')
    args = parser.parse_args()
    methode = {'lire': 'GET', 'creer': 'POST', 'modifier': 'PATCH', 'supprimer': 'DELETE'}[args.action]
    url = BASE_URL + '/posts'
    data = None
    if args.action == 'creer':
        data = {'title': args.titre, 'body': args.contenu, 'userId': 1}
    else:
        url += f'/{args.id}'
        if args.action == 'modifier':
            data = {'title': args.titre}
    try:
        rep = requests.request(methode, url, json=data, headers=HEADERS, timeout=TIMEOUT)
        rep.raise_for_status()
        print(rep.status_code, rep.json())
    except requests.exceptions.RequestException as err:
        parser.exit(1, f'Erreur : {err}\n')

if __name__ == '__main__':
    main()
