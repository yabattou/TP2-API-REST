import requests
from api import BASE_URL, TIMEOUT


def get_user(user_id):
    rep = requests.get(f'{BASE_URL}/users/{user_id}', timeout=TIMEOUT)
    rep.raise_for_status()
    return rep.json()


def main():
    rep = requests.get(f'{BASE_URL}/users/1', timeout=TIMEOUT)
    rep.raise_for_status()
    profil = rep.json()
    print(rep.status_code, profil, type(profil))
    print('Nom :', profil['name'])
    print('Email :', profil['email'])
    print('Ville :', profil['address']['city'])
    print('Test get_user :', get_user(3)['name'])
    # La route /users renvoie une liste de dictionnaires.
    rep = requests.get(f'{BASE_URL}/users', timeout=TIMEOUT)
    rep.raise_for_status()
    for personne in rep.json():
        print(f"[{personne['id']}] {personne['name']} - {personne['company']['name']}")

if __name__ == '__main__':
    main()
