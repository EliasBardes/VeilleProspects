import pandas as pd


# 1. Lecture du fichier CSV
def lire_csv(chemin):
    df = pd.read_csv(chemin, dtype=str)
    return df




"""Compter les valeurs manquantes dans le dataset"""

def count_nb_manquante(df):
    return pd.isna(df).sum()



"""Identififer les types de colonnes qui contiennent des nombres"""

def identifier_colonnes_non_numeriques(df, colonnes_attendues):
    colonnes_problematiques = []

    for colonne in colonnes_attendues:
        if not pd.api.types.is_numeric_dtype(df[colonne]):
            colonnes_problematiques.append(colonne)

    return colonnes_problematiques



"""compter le nb de colonne"""

def compter_colonnes(df):
    return df.shape[1]



"""Identifier les colonnes non numériques dans le dataset """

def identifier_colonnes_numeriques(df):
    return df.select_dtypes(include="number").columns.tolist()



# 2. Exploration des données
def explorer_donnees(df):
    informations = {
        "nombre_lignes": len(df),
        "dimensions": df.shape,
        "colonnes": df.columns.tolist(),
        "types": df.dtypes,
        "valeurs_manquantes": df.isna().sum()
    }

    return informations


# 3. Nettoyage des données

def normaliser_texte(df):
    df = df.copy()

    # Normalisation du texte
    for colonne in df.columns:
        df[colonne] = df[colonne].str.strip()

    for colonne in ["raison_sociale", "segment", "charge_affaire"]:
        df[colonne] = df[colonne].str.upper()
    return df

def supprimer_champs_vides(df):
    # Définir les colonnes obligatoires
    colonnes_obligatoires = [
        "raison_sociale",
        "siren",
        "departement",
        "segment",
        "date_contact",
        "charge_affaire"
    ]

    # Suppression des champs vides
    vides = (
        df[colonnes_obligatoires].isna() |
        (df[colonnes_obligatoires] == "")
    ).any(axis=1)

    nombre_rejets = int(vides.sum())

    df = df.loc[~vides].copy()
    return df, nombre_rejets

def valider_siren(df):
    # Validation des SIREN
    siren_invalide = ~df["siren"].str.fullmatch(
        r"[0-9]{9}", na=False
    )

    nombre_rejets = int(siren_invalide.sum())

    df = df.loc[~siren_invalide].copy()
    return df, nombre_rejets
def valider_departements(df):
    # Validation des départements
    departement_invalide = ~df["departement"].str.fullmatch(
        r"[0-9]{2}", na=False
    )

    nombre_rejets = departement_invalide.sum()

    df = df.loc[~departement_invalide].copy()

    return df, nombre_rejets
def valider_dates(df):

    df = df.copy()
    # Vérification du format des dates
    format_valide = df["date_contact"].str.fullmatch(
        r"[0-9]{4}-[0-9]{2}-[0-9]{2}",
        na=False
    )

    # Conversion des dates
    df["date_contact"] = pd.to_datetime(
        df["date_contact"],
        format="%Y-%m-%d",
        errors="coerce"
    )

    # Identification des dates invalides
    date_invalide = ~format_valide | df["date_contact"].isna()

    nombre_rejets = date_invalide.sum()

    df = df.loc[~date_invalide].copy()
    return df, nombre_rejets
def supprimer_doublons(df):
    # Suppression des doublons
    doublons = df.duplicated()

    nombre_rejets = doublons.sum()

    df = df.drop_duplicates().copy()
    return df, nombre_rejets

def nettoyer_donnees(df):

    rejets = {}

    df = normaliser_texte(df)

    df, rejets["champ_vide"] = supprimer_champs_vides(df)

    df, rejets["siren_invalide"] = valider_siren(df)

    df, rejets["departement_invalide"] = valider_departements(df)

    df, rejets["date_invalide"] = valider_dates(df)

    df, rejets["doublon"] = supprimer_doublons(df)

    return df, rejets


# 4. Calcul du bilan du nettoyage
def calculer_bilan(nombre_initial, df, rejets):

    total_rejets = sum(rejets.values())

    if nombre_initial > 0:
        taux_rejet = (total_rejets / nombre_initial) * 100
    else:
        taux_rejet = 0

    bilan = {
        "nombre_initial": nombre_initial,
        "nombre_conserve": len(df),
        "total_rejets": total_rejets,
        "rejets_par_motif": rejets,
        "taux_rejet": round(taux_rejet, 2)
    }

    return bilan


def afficher_exploration(informations):

     print("===== EXPLORATION DES DONNEES =====")

     for cle, valeur in informations.items():
            print(cle, ":", valeur)

def afficher_bilan(bilan):
        print("\n===== BILAN DU NETTOYAGE =====")

        print("Nombre de lignes initiales :", bilan["nombre_initial"])
        print("Nombre de lignes conservées :", bilan["nombre_conserve"])
        print("Nombre de lignes rejetées :", bilan["total_rejets"])

        print("\nDétail des rejets par motif :")

        for motif, nombre in bilan["rejets_par_motif"].items():
            print(motif, ":", nombre)

        print("\nTaux de rejet :", bilan["taux_rejet"], "%")
def verifier_resultats(nombre_initial, df, bilan):
        print("\n===== VERIFICATION =====")

        print("Cohérence des compteurs :")
        print(nombre_initial == len(df) + bilan["total_rejets"])

        print("\nValeurs manquantes restantes :")
        print(df.isna().sum())

        print("\nDoublons restants :")
        print(df.duplicated().sum())

        print("\nTypes des colonnes :")
        print(df.dtypes)

        print("\nAperçu des données nettoyées :")
        print(df.head())

if __name__ == "__main__":

    # Lecture
    df = lire_csv("dataset.csv")
    nombre_initial = len(df)

    # Exploration
    informations = explorer_donnees(df)
    afficher_exploration(informations)

    # Nettoyage
    df_propre, rejets = nettoyer_donnees(df)

    # Bilan
    bilan = calculer_bilan(nombre_initial, df_propre, rejets)
    afficher_bilan(bilan)

    # Vérification
    verifier_resultats(nombre_initial, df_propre, bilan)