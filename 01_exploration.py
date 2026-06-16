
# je teste juste les fonctions principales pour voir ce qu'on peut recuperer

from google_play_scraper import app, search, reviews, Sort

test_id = "com.calm.android"  

# 1. infos d'une appli
infos = app(test_id, lang="en", country="us")
print("Titre :", infos["title"])
print("Score :", infos["score"])
print("Installs :", infos["installs"])
print("Genre :", infos["genre"])
print("Dev :", infos["developer"])
print(list(infos.keys()))  

print()

# 2. recherche par mot cle
resultats = search("mental health AI", lang="en", country="us", n_hits=5)
for r in resultats:
    print(r["appId"], "-", r["title"])

print()

# 3. quelques reviews
result, token = reviews(test_id, lang="en", country="us", sort=Sort.NEWEST, count=5)
for r in result:
    print(r["userName"], ":", r["content"][:80])


print(type(result[0]["at"]))
