import pandas as pd


# Exporter le CSV
def exporter_csv(df, chemin="rapport.csv"):
    """Écrit une ligne par enregistrement valide. Renvoie le chemin."""
    df.to_csv(chemin, index=False, encoding="utf-8")
    return chemin


# Test du module
if __name__ == "__main__":
    test = pd.DataFrame({"siren": ["012345678"], "departement": ["75"]})
    print(exporter_csv(test, "test_rapport.csv"))