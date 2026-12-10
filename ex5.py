import requests
import api
from api import BASE_URL, TIMEOUT


def get_user(user_id):
    try:
        rep = requests.get(f'{BASE_URL}/users/{user_id}', timeout=TIMEOUT)
        rep.raise_for_status()
        return rep.json()
    except requests.exceptions.HTTPError as err:
        if err.response.status_code == 404:
            print(f'Utilisateur {user_id} introuvable')
        else:
            print('Erreur HTTP :', err)
    except requests.exceptions.Timeout:
        print('Délai dépassé')
    except requests.exceptions.ConnectionError:
        print('Serveur inaccessible')
    except requests.exceptions.RequestException as err:
        print(err)
    return None


def appel_api(url, tentatives=3):
    try:
        return api.appel_api(url, tentatives)
    except api.APIIndisponible as err:
        print(err)
        return None


def main():
    try:
        rep = requests.get(BASE_URL + '/users/999', timeout=TIMEOUT)
        print('Code :', rep.status_code, 'JSON :', rep.json())
    except (requests.exceptions.RequestException, ValueError) as err:
        print(err)
    print(get_user(1))
    print(get_user(999))
    try:
        requests.get('https://jsonplaceholder.invalid', timeout=TIMEOUT)
    except requests.exceptions.Timeout:
        print('Timeout')
    except requests.exceptions.ConnectionError:
        print('ConnectionError')
    # Un délai volontairement très court permet de tester le timeout.
    try:
        requests.get(BASE_URL + '/users', timeout=0.001)
    except requests.exceptions.Timeout:
        print('Timeout intercepté')
    except requests.exceptions.ConnectionError:
        print('ConnectionError interceptée')
    print(appel_api(BASE_URL + '/users/1'))
    print(appel_api(BASE_URL + '/users/999'))
    print(appel_api('https://jsonplaceholder.invalid'))

if __name__ == '__main__':
    main()
