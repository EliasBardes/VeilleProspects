from traitement.lecture import (
    lire_csv,
    valider_siren,
    valider_departements,
    valider_dates
)
from traitement.enrichissement import enrich_prospects
from traitement.export import exporter_csv, exporter_json

import traitement.analyse as analyse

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
    
    # <<==== Partie analyse ====>>
    # Nettoyage des doublons afin d'évitez les doublons
    df_enrichi["segment"] = df_enrichi["segment"].astype(str).str.strip().str.upper()
    # 5. Nombre de prospect par segment et par catégorie 
    print(analyse.stat_prospect(df_enrichi),end="\n\n\n\n")

    # 6. Calcul de la médiane et de la moyenne  
    avg, median = analyse.avg_and_med(df_enrichi)
    print(f'La moyenne est de {avg} et la médiane est de {median}',end="\n\n\n\n")

    # 7. Top 5 des département avec le plus de prospect sans annonce
    top = analyse.top_5_none_annoucement(df_enrichi)
    print("Top 5 des départements avec le plus de prospects sans annonce")
    print(top.to_string())