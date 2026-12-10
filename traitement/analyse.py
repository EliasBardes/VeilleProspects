import numpy as np
import pandas as pd
from . import lecture as read
from . import enrichissement


#Fonction : Tous les fichier deja nettoye pour commencer l'analyse 
def analyse_nettoyage(chemin):
    df_cleaned, reject = read.nettoyer_donnees(read.lire_csv(chemin))
    #on s'intéresse pas au reject (une des valeurs renvoyé par la fonction nettoyer_donnees)
    return df_cleaned 

#Fonction : Le nombre de prospect par segment et par catégorie
def stat_prospect(df) :
    #groupby par rapport a segment et a leur categorie
    stat_prospect_bySeg = df.groupby(['segment', 'categorie']).agg(
        nb_prospect = ('siren', 'count'),
        nb_siren_uniq = ('siren', 'nunique')
    )
    return stat_prospect_bySeg

#Fontion : calcul mediane et moyenne
def avg_and_med (df):
    #conversion des type str des dates en date time pour les calculs
    contact_day = pd.to_datetime(df["date_contact"])
    annouce_day = pd.to_datetime(df["date_derniere_annonce"])

    #delais des jours en utilisant dt.days de pandas qui renvoie les jours en entier 
    delay = (contact_day - annouce_day).dt.days
    delay_valide = delay.dropna().to_numpy()

    if len(delay_valide) == 0:
        return None, None
    
    #calcul de la mediane et de la moyenne avec Numpy
    avg = np.nanmean(delay)
    median = np.nanmedian(delay)

    # round(float()) permet de convertir en float a l'arrondi pour évitez un résultat de ce type "(np.float64(67.85955056179775), np.float64(64.0))" 
    # qui plante au JSON (JSON pas compatible avec le format Numpy)
    return round(float(avg), 2), round(float(median), 2)
    
def top_5_none_annoucement(df, n=5):
    sans_annonce = df[df["categorie"] == "sans annonce"]

    top = (
        sans_annonce
        .groupby("departement")
        .agg(
            nb_prospects=("siren", "size"),
            nb_siren_uniques=("siren", "nunique"),
        )
        .sort_values(["nb_prospects", "nb_siren_uniques"], ascending=False)
        .head(n)
        .reset_index()
    )

    top.index = top.index + 1          # classement 1, 2, 3...
    top.index.name = "rang"
    return top


if __name__ == "__main__":   
    df_propre = analyse_nettoyage("dataset.csv")

    df_enrichi, appels_api = enrichissement.enrich_prospects(df_propre)

    print("--- Question 5 ---")
    print(stat_prospect(df_enrichi))

    print("\n--- Question 6 ---")
    print(avg_and_med(df_enrichi))

    print("\n--- Question 7 ---")
    print(top_5_none_annoucement(df_enrichi))