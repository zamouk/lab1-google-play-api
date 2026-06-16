
import json
import time
from google_play_scraper import app, search, reviews_all, Sort

KEYWORDS = [
    "mental health AI",
    "AI therapist",
    "wellness AI chatbot",
    "AI mood tracker",
    "anxiety AI assistant",
    "AI meditation coach",
    "mental wellness chatbot",
    "AI emotional support",
]

# applis connues du secteur, a verifier/completer 
SEED_APP_IDS = [
    "com.wysa.wysa",
    "ai.youper.app",
    "com.calm.android",
    "com.getsomeheadspace.android",
    "de.minddoc.app.minddoc",
]

LANG = "en"
COUNTRY = "us"
MAX_RESULTS_PER_KEYWORD = 20
PAUSE = 1
MAX_REVIEWS_PAR_APP = 500
OUTPUT_FILE = "mental_health_wellness_ai_apps.json"


def trouver_apps_par_mots_cles():
    app_ids = set()
    for mot in KEYWORDS:
        print(f"recherche : {mot}")
        try:
            resultats = search(mot, lang=LANG, country=COUNTRY, n_hits=MAX_RESULTS_PER_KEYWORD)
            for r in resultats:
                app_ids.add(r["appId"])
        except Exception as e:
            print(f"  souci avec ce mot cle : {e}")
        time.sleep(PAUSE)
    return app_ids


def recuperer_infos_app(app_id):
    try:
        return app(app_id, lang=LANG, country=COUNTRY)
    except Exception as e:
        print(f"  pas trouve {app_id} : {e}")
        return None


def recuperer_reviews_app(app_id, limite=MAX_REVIEWS_PAR_APP):
    try:
        avis = reviews_all(
            app_id,
            sleep_milliseconds=200,
            lang=LANG,
            country=COUNTRY,
            sort=Sort.NEWEST,
        )
        return avis[:limite]
    except Exception as e:
        print(f"  pas pu recuperer les reviews de {app_id} : {e}")
        return []


def sauvegarder(data):
    
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2, default=str)


def main():
    app_ids = trouver_apps_par_mots_cles()
    app_ids.update(SEED_APP_IDS)
    print(f"\n{len(app_ids)} applis trouvees\n")

    data = {"apps": {}, "reviews": {}}

    try:
        for i, app_id in enumerate(sorted(app_ids), start=1):
            print(f"[{i}/{len(app_ids)}] {app_id}")

            infos = recuperer_infos_app(app_id)
            if infos is None:
                continue
            data["apps"][app_id] = infos

            avis = recuperer_reviews_app(app_id)
            data["reviews"][app_id] = avis
            print(f"  {len(avis)} reviews")

            sauvegarder(data) 
            time.sleep(PAUSE)

    except KeyboardInterrupt:
        print("\ninterrompu manuellement, sauvegarde de ce qu'on a deja")
        sauvegarder(data)

    print("\nfini")
    print("applis :", len(data["apps"]))
    print("reviews totales :", sum(len(v) for v in data["reviews"].values()))


if __name__ == "__main__":
    main()
