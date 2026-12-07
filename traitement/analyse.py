import lecture as read
import numpy as np
import pandas as pd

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

    #calcul de la mediane et de la moyenne avec Numpy
    avg = np.nanmean(delay)
    median = np.nanmedian(delay)

    # round(float()) permet de convertir en float a l'arrondi pour évitez un résultat de ce type "(np.float64(67.85955056179775), np.float64(64.0))" 
    # qui plante au JSON (JSON pas compatible avec le format Numpy)
    return round(float(avg), 2), round(float(median), 2)
    
def top_5_none_annoucement(df):
    df_nan_announce = df[df["categorie"] == "sans annonce"]
    by_department = df_nan_announce.groupby("departement")["siren"].count().sort_values(ascending=False).head(5)
    return by_department



if __name__ == "__main__":
    df_test = analyse_nettoyage("dataset.csv")

    # Simulation temporaire de l'étape 3 en attnte de reponse donc aléatoire pour les donné avec une seed pour avoir le meme aléatoire 
    np.random.seed(42)
    df_test["categorie"] = np.random.choice(
        ["avec annonce récente", "avec annonce ancienne", "sans annonce"],
        size=len(df_test),
    )
    df_test["date_derniere_annonce"] = np.where(
        df_test["categorie"] == "sans annonce", None, "2026-01-15"
    )

    # Test de ta fonction
    print(stat_prospect(df_test))

    print(avg_and_med(df_test))

    print(top_5_none_annoucement(df_test))