import pandas as pd
import os

# Chemin vers le CSV généré
input_file = "data/raw/dataset_fianarantsoa_osm.csv"
output_file = "data/raw/dataset_fianarantsoa_osm_betsileo.csv"

# Charger le CSV
df = pd.read_csv(input_file)

# Dictionnaire de traduction vers Betsileo
TRADUCTION_BETSILEO = {
    # Jours
    "Lundi": "Alatsinainy",
    "Mardi": "Talata",
    "Mercredi": "Alarobia",
    "Jeudi": "Alakamisy",
    "Vendredi": "Zoma",
    "Samedi": "Sabotsy",
    "Dimanche": "Alahady",
    
    # Météo
    "Soleil": "Mananigna",
    "Nuageux": "Mandrahogna",
    "Pluie": "Moragna",
    
    # Travaux
    "Oui": "Eka",
    "Non": "Tsia",
    
    # Type de route
    "Urbaine": "Andrenivohitsa",
    "Principale": "Lalana soa",
    "Secondaire": "Lalan-dratsy",
    
    # Congestion
    "Faible": "Ambany",
    "Moyen": "Antonony",
    "Élevé": "Ambony"
}

def translate_to_betsileo(df):
    """Traduit les colonnes qualitatives en Betsileo."""
    colonnes_a_traduire = ["Jour", "Meteo", "Accident", "Travaux", "Type_Route", "Congestion"]
    for col in colonnes_a_traduire:
        df[col] = df[col].map(TRADUCTION_BETSILEO).fillna(df[col])  # conserve la valeur si non trouvée
    return df

# Traduction
df = translate_to_betsileo(df)

# Sauvegarde
os.makedirs(os.path.dirname(output_file), exist_ok=True)
df.to_csv(output_file, index=False)

print(f"Dataset traduit en Betsileo sauvegardé ici : {output_file}")