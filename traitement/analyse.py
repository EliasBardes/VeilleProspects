

import pandas as pd


# 5. Nombre de prospects par segment et par catégorie
def compter_prospects_par_segment(df):

    resultats = df.groupby(
        ["segment", "categorie"]
    ).size().reset_index(name="nombre_prospects")

    return resultats
