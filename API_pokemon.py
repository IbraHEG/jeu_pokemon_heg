# Interroge l'API de pokeAPI pour un nom de Pokémon et retourne l'image (sprite home) de ce Pokémon

import requests
import time

def API_pokemon(pokemon_name):
    url = f"https://pokeapi.co/api/v2/pokemon/{pokemon_name.lower().strip()}"

    for tentative in range(3):
        try:
            response = requests.get(url)
            response.raise_for_status()  # Lève une erreur si le statut HTTP n'est pas 200
            
            data = response.json()
            return data.get("sprites", {}).get("other", {}).get("home", {}).get("front_default")
            
        except Exception as e:
            print(f"Tentative {tentative + 1}/3 échouée (API Pokémon) : {e}")
            if tentative < 2:
                time.sleep(3)
            else:
                print("Toutes les tentatives ont échoué pour l'API Pokémon.")
                return "erreur"


#print(API_pokemon("heatran"))