#exporter csv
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

#exporter_json
    import json
import pandas as pd


# Exporter le CSV
def exporter_csv(df, chemin="rapport.csv"):
    """Écrit une ligne par enregistrement valide. Renvoie le chemin."""
    df.to_csv(chemin, index=False, encoding="utf-8")
    return chemin


# Exporter le JSON
def exporter_json(resultats, chemin="rapport.json"):
    """Écrit les résultats agrégés dans un fichier JSON. Renvoie le chemin."""
    with open(chemin, "w", encoding="utf-8") as f:
        json.dump(resultats, f, ensure_ascii=False, indent=2)
    return chemin


# Test du module
if __name__ == "__main__":
    test = pd.DataFrame({"siren": ["012345678"], "departement": ["75"]})
    print(exporter_csv(test, "test_rapport.csv"))
    print(exporter_json({"lues": 1}, "test_rapport.json"))