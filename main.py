import traitement.lecture as read

import traitement.enrichissement as enrichissement

import traitement.analyse as analyse

if __name__ == "__main__":

    df = read.lire_csv("dataset.csv")

    #  1 . validation des SIREN et des départements
    df, rejets_siren = read.valider_siren(df)
    df, rejets_departement = read.valider_departements(df)

    print("SIREN invalides :", rejets_siren)
    print("Départements invalides :", rejets_departement)

    # 2 . validation des dates de contact
    df, rejets_date = read.valider_dates(df)

    print("Dates invalides :", rejets_date)

    # Affichage des données validées
    print(df.head())

    # 3. Enrichissement via l'API BODACC
    df_enrichi, appels_api = enrichissement.enrich_prospects(df)
    print("Appels API effectués :", appels_api)


    
    
    # <<==== Partie analyse ====>>
    # Nettoyage des doublons afin d'évitez les doublons
    df_enrichi["segment"] = df_enrichi["segment"].astype(str).str.strip().str.upper()
    # 5. Nombre de prospect par segment et par catégorie 
    print(analyse.stat_prospect(df_enrichi),end="\n\n\n\n")

    # 6. Calcul de la médiane et de la moyenne  
    avg, median = analyse.avg_and_med(df_enrichi)
    print(f'La moyenne est de {avg} et la médiane est de {median}',end="\n\n\n\n")

    # 7. Top 5 des département avec le plus de prospect sans annonce
    print(analyse.top_5_none_annoucement(df_enrichi),end="\n\n\n\n") 