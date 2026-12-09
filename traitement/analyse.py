import pandas as pd


"""Import du Dataset et affichage des 5 première lignes"""
def data_importing():
    return pd.read_csv("dataset.csv")

df = data_importing()
df.head()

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

