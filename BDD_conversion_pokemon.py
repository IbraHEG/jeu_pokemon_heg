# Lit le fichier JSON "conversion_pokemon.json" et renvoie le nom anglais et français du Pokémon
# en fonction de la météo et de l'environnement correspondant

import json

def conversion_pokemon(environnement, meteo, chemin_fichier = "conversion_pokemon.json") :
    try :
        with open(chemin_fichier, "r", encoding="utf-8") as fichier:
            donnees = json.load(fichier)

        environnement = environnement.strip().lower()
        meteo = meteo.strip().lower()

        for env_cle, meteos in donnees.items():
            if env_cle.lower() == environnement:
                for meteo_cle, infos in meteos.items():
                    if meteo_cle.lower() == meteo:
                        return infos["pokemon"], infos["pokemon_fr"]
        return "erreur", "erreur"
                    
    except Exception as e:
        return "erreur", "erreur"


#nom_pokemon_en, nom_pokemon_fr = conversion_pokemon("Nuage", "Grêle")
#print(nom_pokemon_en, nom_pokemon_fr)