from collections import Counter
from api import get_ressource

# Trois requêtes HTTP en cas de succès, une par route.

def main():
    personnes = {u['id']: u for u in get_ressource('users', 1)}
    articles = {p['id']: p for p in get_ressource('posts', 1)}
    messages = get_ressource('comments', 1)
    par_article = Counter(c['postId'] for c in messages)

    def afficher_article(post_id):
        article = articles[post_id]
        print('Titre :', article['title'])
        print('Auteur :', personnes[article['userId']]['name'])
        print('Commentaires :', par_article[post_id])

    afficher_article(1)
    recus = Counter({uid: 0 for uid in personnes})
    for pid, article in articles.items():
        recus[article['userId']] += par_article[pid]
    maximum = max(recus.values(), default=0)
    for uid, total in recus.items():
        if total == maximum:
            print(personnes[uid]['name'], ':', total, 'commentaires (maximum)')
    domaines = {c['email'].rsplit('@', 1)[-1] for c in messages
                if articles[c['postId']]['userId'] == 1 and '@' in c['email']}
    print('Domaines :')
    print('\n'.join(sorted(domaines)))

if __name__ == '__main__':
    main()
