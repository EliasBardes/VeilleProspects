from traitement.lecture import (
    lire_csv,
    valider_siren,
    valider_departements,
    valider_dates
)
from traitement.enrichissement import enrich_prospects
from traitement.export import exporter_csv, exporter_json

if __name__ == "__main__":

    df = lire_csv("dataset.csv")

    # 1. validation des SIREN et des départements
    df, rejets_siren = valider_siren(df)
    df, rejets_departement = valider_departements(df)

    print("SIREN invalides :", rejets_siren)
    print("Départements invalides :", rejets_departement)

    # 2. validation des dates de contact
    df, rejets_date = valider_dates(df)

    print("Dates invalides :", rejets_date)

    # 3. enrichissement avec l'API BODACC
    print("Appel de l'API en cours...")
    df_enrichi, appels_api = enrich_prospects(df)
    print("API terminée :", appels_api, "appels")

    # Affichage du classement des prospects
    print(df_enrichi[["siren", "nb_annonces", "date_derniere_annonce", "categorie"]])

    # 4. écriture des fichiers de sortie
    exporter_csv(df_enrichi, "rapport.csv")
    exporter_json({"appels_api": appels_api}, "rapport.json")
    print("Fichiers rapport.csv et rapport.json écrits")