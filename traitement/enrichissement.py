"""Étape 3 : enrichissement des prospects avec l'API BODACC.

Chaque SIREN distinct n'est interrogé qu'une seule fois (dictionnaire cache).
"""
from datetime import datetime

import pandas as pd
import requests

BODACC_API_URL = (
    "https://bodacc-datadila.opendatasoft.com/api/explore/v2.1/"
    "catalog/datasets/annonces-commerciales/records"
)

SANS_ANNONCE = {
    "nb_annonces": 0,
    "date_derniere_annonce": None,
    "type_derniere_annonce": None,
    "categorie": "sans annonce",
}


def query_bodacc_siren(siren: str, limit: int = 20, timeout: int = 5) -> dict | None:
    """Interroge BODACC pour un SIREN.

    Renvoie None si l'appel échoue (réseau, statut != 200, JSON invalide).
    Renvoie {"total_count": 0, "results": []} si l'API répond sans annonce.
    """
    params = {
        "where": f'registre like "{siren}"',
        "order_by": "dateparution desc",  # la 1re annonce est la plus récente
        "limit": limit,
    }

    try:
        response = requests.get(BODACC_API_URL, params=params, timeout=timeout)
    except requests.RequestException:
        return None

    if response.status_code != 200:
        return None

    try:
        data = response.json()
    except ValueError:
        return None

    results = data.get("results", [])
    if not results:  # cas normal : SIREN fictif
        return {"total_count": 0, "results": []}

    return {"total_count": data.get("total_count", len(results)), "results": results}


def summarize_announcements(api_payload: dict | None, recent_days: int = 365,
                            today: datetime | None = None) -> dict:
    """Extrait la dernière annonce et classe le prospect.

    Catégories : "avec annonce récente" (<= recent_days jours),
    "avec annonce ancienne", "sans annonce".
    """
    if not api_payload or not api_payload.get("results"):
        return dict(SANS_ANNONCE)

    results = api_payload["results"]
    dated = [r for r in results if r.get("dateparution")]
    if not dated:
        return {**SANS_ANNONCE, "nb_annonces": api_payload.get("total_count", len(results))}

    latest = max(dated, key=lambda r: str(r["dateparution"]))
    latest_date_str = str(latest["dateparution"])[:10]

    try:
        latest_date = datetime.strptime(latest_date_str, "%Y-%m-%d")
    except ValueError:
        return {**SANS_ANNONCE, "nb_annonces": api_payload.get("total_count", len(results))}

    age = ((today or datetime.now()) - latest_date).days
    categorie = "avec annonce récente" if age <= recent_days else "avec annonce ancienne"

    return {
        "nb_annonces": api_payload.get("total_count", len(results)),
        "date_derniere_annonce": latest_date_str,
        "type_derniere_annonce": latest.get("familleavis_lib"),
        "categorie": categorie,
    }


def interroger_sirens(sirens) -> tuple[dict, dict, int]:
    """Interroge chaque SIREN distinct une seule fois.

    Renvoie (resumes, erreurs, nb_appels) :
      resumes   {siren: résumé de la dernière annonce}
      erreurs   {siren: True si l'appel a échoué}  (≠ "aucune annonce")
      nb_appels nombre d'appels réellement effectués
    """
    resumes, erreurs = {}, {}
    for siren in pd.Series(sirens).dropna().astype(str).str.strip().unique():
        payload = query_bodacc_siren(siren)
        erreurs[siren] = payload is None
        resumes[siren] = summarize_announcements(payload)
    return resumes, erreurs, len(resumes)


def enrich_prospects(df: pd.DataFrame) -> tuple[pd.DataFrame, int]:
    """Ajoute les colonnes API au DataFrame nettoyé. Renvoie (df, appels_api)."""
    enriched = df.copy()
    resumes, erreurs, appels_api = interroger_sirens(enriched["siren"])

    cles = enriched["siren"].astype(str).str.strip()
    for colonne in SANS_ANNONCE:
        enriched[colonne] = cles.map(
            lambda s, c=colonne: resumes.get(s, SANS_ANNONCE)[c]
        )
    enriched["erreur_api"] = cles.map(lambda s: erreurs.get(s, False))

    return enriched, appels_api


if __name__ == "__main__":
    test_df = pd.DataFrame({
        "siren": ["318470926", "318470926", "000000000"],
        "departement": ["69", "69", "75"],
        "segment": ["INDUSTRIE", "INDUSTRIE", "SERVICES"],
        "date_contact": ["2026-01-22"] * 3,
    })
    result, calls = enrich_prospects(test_df)
    print("Appels API :", calls, "(attendu : 2)")
    print(result[["siren", "nb_annonces", "date_derniere_annonce", "categorie", "erreur_api"]])
