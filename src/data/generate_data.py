import os
import osmnx as ox
import pandas as pd
import random
import numpy as np
from datetime import datetime, timedelta

# 1. Charger la carte routière réelle
place_name = "Fianarantsoa, Madagascar"
graph = ox.graph_from_place(place_name, network_type='drive')

# Convertir en GeoDataFrame (routes)
edges = ox.graph_to_gdfs(graph, nodes=False)

# Fonction pour générer un point sur une route réelle
def random_point_on_road():
    edge = edges.sample(1).iloc[0]
    geom = edge.geometry
    if geom.geom_type == "LineString":
        point = geom.interpolate(random.uniform(0, geom.length))
        return point.y, point.x
    return None, None

# PARAMÈTRES
nb_lignes = 5000
start_date = datetime(2025, 1, 1)

jours_map = ["Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi", "Samedi", "Dimanche"]

# Météo réaliste Madagascar
def get_meteo(mois):
    if mois in [11, 12, 1, 2, 3]:
        return random.choices(["Pluie", "Nuageux", "Soleil"], [0.6, 0.3, 0.1])[0]
    elif mois in [6, 7, 8]:
        return random.choices(["Soleil", "Nuageux"], [0.8, 0.2])[0]
    else:
        return random.choices(["Soleil", "Nuageux", "Pluie"], [0.4, 0.4, 0.2])[0]

def generer_congestion(nb_vehicules, vitesse, accident, travaux):
    score = 0
    if nb_vehicules > 150:
        score += 2
    elif nb_vehicules > 80:
        score += 1
    if vitesse < 15:
        score += 2
    elif vitesse < 30:
        score += 1
    if accident == "Oui":
        score += 2
    if travaux == "Oui":
        score += 1
    if score >= 4:
        return "Élevé"
    elif score >= 2:
        return "Moyen"
    return "Faible"

data = []

for i in range(nb_lignes):
    delta_days = random.randint(0, 364)
    date = start_date + timedelta(days=delta_days)
    jour = jours_map[date.weekday()]
    mois = date.month

    # Heure
    heure = random.randint(6, 19)
    minute = random.choice([0, 15, 30, 45])
    heure_str = f"{heure:02d}:{minute:02d}"

    # Trafic
    if 7 <= heure <= 9 or 16 <= heure <= 19:
        nb_vehicules = random.randint(120, 220)
        vitesse = random.randint(5, 20)
    else:
        nb_vehicules = random.randint(40, 120)
        vitesse = random.randint(20, 50)

    # Météo
    meteo = get_meteo(mois)
    if meteo == "Pluie":
        vitesse -= random.randint(5, 10)

    accident = random.choices(["Oui", "Non"], [0.1, 0.9])[0]
    travaux = random.choices(["Oui", "Non"], [0.2, 0.8])[0]

    # Coordonnées réelles (OpenStreetMap)
    lat, lon = random_point_on_road()
    if lat is None:
        continue

    route = random.choice(["Urbaine", "Principale", "Secondaire"])
    congestion = generer_congestion(nb_vehicules, vitesse, accident, travaux)

    data.append([
        i+1, date.strftime("%Y-%m-%d"), heure_str, jour,
        lat, lon, nb_vehicules, vitesse,
        meteo, accident, travaux, route, congestion
    ])

# Colonnes
columns = [
    "ID", "Date", "Heure", "Jour",
    "Latitude", "Longitude",
    "Nb_Vehicules", "Vitesse_Moy (km/h)",
    "Meteo", "Accident", "Travaux",
    "Type_Route", "Congestion"
]

df = pd.DataFrame(data, columns=columns)

# Créer le dossier data/raw si nécessaire
output_dir = os.path.join("data", "raw")
os.makedirs(output_dir, exist_ok=True)

# Chemin complet pour le CSV
file_path = os.path.join(output_dir, "dataset_fianarantsoa_osm.csv")

df.to_csv(file_path, index=False)

print(f"Dataset avec routes réelles généré et sauvegardé ici : {file_path}")