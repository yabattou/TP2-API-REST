import time
import requests

BASE_URL = 'https://jsonplaceholder.typicode.com'
TIMEOUT = 2
nb_requetes = 0

class APIIndisponible(Exception):
    pass


def appel_api(url, tentatives=3):
    global nb_requetes
    for i in range(tentatives):
        nb_requetes += 1
        try:
            rep = requests.get(url, timeout=TIMEOUT)
            if rep.status_code < 500:
                rep.raise_for_status()
                return rep.json()
            print('Erreur serveur :', rep.status_code)
        except (requests.exceptions.Timeout, requests.exceptions.ConnectionError) as err:
            print(type(err).__name__)
        except (requests.exceptions.RequestException, ValueError) as err:
            raise APIIndisponible(str(err)) from err
        # Attente exponentielle uniquement entre deux tentatives.
        if i + 1 < tentatives:
            time.sleep(2 ** i)
    raise APIIndisponible(f'Impossible de récupérer {url}')


def get_ressource(nom, tentatives=3):
    return appel_api(f'{BASE_URL}/{nom}', tentatives)
