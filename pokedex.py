# Des fonctions pour ajouter des Pokémon dans le pokedex

import json

# Charger le pokedex depuis le fichier json
def charger_pokedex():
    with open('pokedex.json', 'r', encoding='utf-8') as f:
        return json.load(f)

# Sauvegarder le pokedex
def sauvegarder_pokedex(pokedex):
    with open('pokedex.json', 'w', encoding='utf-8') as f:
        json.dump(pokedex, f, ensure_ascii=False, indent=4)

# Vérifie si le Pokémon est déjà capturé dans le Pokédex.
#   - S'il n'est pas capturé : met à jour son statut (captured = True) et enregistre l'URL de l'image.
#   - S'il est déjà capturé : ne fait rien.
def ajout_pokedex(nom_pokemon_en, image_url):

    try :
        pokedex = charger_pokedex()
        
        if nom_pokemon_en in pokedex:
            if not pokedex[nom_pokemon_en]["captured"]:
                pokedex[nom_pokemon_en]["captured"] = True
                pokedex[nom_pokemon_en]["image_url"] = image_url
                sauvegarder_pokedex(pokedex)

    except Exception as e :
        print(f"Erreur dans ajout_pokedex : {e}")