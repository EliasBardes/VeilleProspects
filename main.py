from traitement.export import exporter_csv, exporter_json

exporter_csv(df_propre, "rapport.csv")
exporter_json({"bilan_nettoyage": bilan}, "rapport.json")