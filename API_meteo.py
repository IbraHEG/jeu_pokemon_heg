# Interroge l'API de Open-Meteo pour un point GPS et retourne la météo actuelle pour ce point

import requests
import time


def API_meteo(latitude, longitude):

  url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current_weather=true"

  # Tableau de conversion des codes WMO

  wmo_table = {
        0: "Soleil",
        1: "Soleil",
        2: "Nuageux",
        3: "Nuageux",
        45: "Brouillard",
        48: "Brouillard",
        51: "Bruine",
        53: "Bruine",
        55: "Bruine",
        56: "Bruine",
        57: "Bruine",
        61: "Pluie",
        63: "Pluie",
        65: "Pluie",
        66: "Pluie",
        67: "Pluie",
        71: "Neige",
        73: "Neige",
        75: "Neige",
        77: "Neige",
        80: "Pluie",
        81: "Pluie",
        82: "Orage",
        85: "Tempête de neige",
        86: "Tempête de neige",
        95: "Orage",
        96: "Grêle",
        97: "Orage",
        99: "Grêle",
    }
  
  for tentative in range(3) :
    try:
      response = requests.get(url)
      response.raise_for_status()  # Lève une erreur si le statut HTTP n'est pas 200

      data = response.json()

      if "current_weather" in data:
        weather = data["current_weather"]
        wmo_code = weather["weathercode"]
        description = wmo_table.get(wmo_code, f"Code météo inconnu ({wmo_code})")
        return description
      
      else:
        print("Aucune donnée météo disponible pour ces coordonnées.")
        return "erreur"

    except Exception as e:
        print(f"Tentative {tentative + 1}/3 échouée : {e}")
        if tentative < 2:
            time.sleep(3)
        else:
            print("Toutes les tentatives ont échoué pour l'API météo.")
            return "erreur"


#print(API_meteo(45.79168, -7.9615))



