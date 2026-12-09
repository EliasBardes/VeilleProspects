from nom_du_fichier import enrich_prospects
# Enrichissement des prospects avec l'API BODACC
df_enrichi, appels_api = enrich_prospects(df_propre)

# Affichage du classement des prospects
print(df_enrichi[["siren", "nb_annonces", "date_derniere_annonce", "categorie"]])