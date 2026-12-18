# Interroge l'API de Esri Land Cover pour un point GPS et retourne le type d'environnement pour ce point

import json
import requests
import time


def API_environnement(latitude, longitude, annee=2025):

    url = ("https://ic.imagery1.arcgis.com/arcgis/rest/services/Sentinel2_10m_LandCover/ImageServer/identify")

    liste_environnements = {
        1: "Eau",
        2: "Forêt",
        4: "Marais",
        5: "Champs",
        7: "Ville",
        8: "Désert",
        9: "Neige",
        10: "Nuage",
        11: "Montagne",
    }

    reponse = requests.get(url, params={
        "f": "json",
        "geometry": json.dumps({
            "x": longitude,
            "y": latitude,
            "spatialReference": {"wkid": 4326}
        }),
        "geometryType": "esriGeometryPoint",
        "mosaicRule": json.dumps({"where": f"Year = {int(annee)}"}),
        "renderingRule": json.dumps({"rasterFunction": "None"}),
        "returnGeometry": "false",
        "returnCatalogItems": "false",
    }, timeout=30)

    for tentative in range(3):
        try :

            # Si le serveur indique une erreur HTTP (ex. 404 ou 500), une exception est déclenchée et la fonction s'interrompt
            reponse.raise_for_status()

            # Met le JSON dans un dictionnaire Python
            data = reponse.json()

            # L'API peut signaler une erreur dans le JSON et declancher une exception
            if "error" in data:
                raise RuntimeError(data["error"])

            # Convertis le code d'environnement de str à int
            try:
                code = int(data.get("value"))
            except (TypeError, ValueError):
                # Vérifie si on est en Antarctique (latitude <= -80)
                if latitude <= -80:
                    return "Neige"
                else:
                    return "Océan"  # les océans ne sont pas inclus dans l'API et renvoi None

            # Convertis le code d'environnement en label
            return liste_environnements.get(code, "erreur")
        
        # Si une erreur survient, la fonction retourne None
        except Exception as e:
            print(f"Tentative {tentative + 1}/3 échouée (API Environnement) : {e}")
        
        # S'il reste des essais, on attend 1 seconde avant de réessayer
        if tentative < 2:
            time.sleep(3)
        else:
            print("Toutes les tentatives ont échoué pour l'API Environnement.")
            return "erreur"


#print(API_environnement(45.79168, -7.9615))