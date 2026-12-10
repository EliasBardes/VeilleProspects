
from traitement.lecture import (
    lire_csv,
    valider_siren,
    valider_departements,
    valider_dates
)
from traitement.analyse import compter_prospects_par_segment

if __name__ == "__main__":

    df = lire_csv("dataset.csv")

    #  1 . validation des SIREN et des départements
    df, rejets_siren = valider_siren(df)
    df, rejets_departement = valider_departements(df)

    print("SIREN invalides :", rejets_siren)
    print("Départements invalides :", rejets_departement)

    # 2 . validation des dates de contact
    df, rejets_date = valider_dates(df)

    print("Dates invalides :", rejets_date)

    # Affichage des données validées
    print(df.head())





    # 5. Nombre de prospects par segment et par catégorie

    resultats = compter_prospects_par_segment(df)

    print("\nNombre de prospects par segment et par catégorie :")
    print(resultats.to_string(index=False))