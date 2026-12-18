# Run ce script pour avoir accès à l'API du jeu

from fastapi import FastAPI, HTTPException
from API_environnement import API_environnement
from API_meteo import API_meteo
from BDD_conversion_pokemon import conversion_pokemon
from API_pokemon import API_pokemon
from pokedex import ajout_pokedex, charger_pokedex

app = FastAPI(
    title="API du Jeu Pokémon",
    description="API pour tester la logique du jeu et la capture de Pokémon.",
    version="1.0"
)

@app.get("/")
def read_root():
    return {"message": "Bienvenue sur l'API du jeu Pokémon ! Utilisez /docs pour voir la documentation interactive."}

# Exemple d'appel : /capturer?latitude=45.79168&longitude=-7.9615
@app.post("/capturer")
def tester_capture(latitude: float, longitude: float):

    try:
        environnement = API_environnement(latitude, longitude)
        meteo = API_meteo(latitude, longitude)
        nom_pokemon_en, nom_pokemon_fr = conversion_pokemon(environnement, meteo)
        pokemon_image_url = API_pokemon(nom_pokemon_en)
        
        if pokemon_image_url == "erreur":
            raise RuntimeError("Échec de l'API Pokémon (Image)")

        # Enregistrement automatique dans le Pokédex
        ajout_pokedex(nom_pokemon_en, pokemon_image_url)

        # Retourne la réponse JSON
        return {
            "status": "success",
            "latitude": latitude,
            "longitude": longitude,
            "environnement": environnement,
            "meteo": meteo,
            "pokemon_en": nom_pokemon_en,
            "pokemon_fr": nom_pokemon_fr,
            "image_url": pokemon_image_url,
            "text": f"Vous avez attrapé {nom_pokemon_fr}"
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/pokedex")
def obtenir_pokedex():
    # Permet de consulter l'état actuel du Pokédex (JSON) via l'API
    return charger_pokedex()