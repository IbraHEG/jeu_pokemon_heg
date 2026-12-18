# Run ce script pour lancer le serveur local flask et recevoir l'URL locale qui permet d'accéder au jeu

from flask import Flask, render_template, request, jsonify
from API_environnement import API_environnement
from API_meteo import API_meteo
from BDD_conversion_pokemon import conversion_pokemon
from API_pokemon import API_pokemon
from pokedex import ajout_pokedex, charger_pokedex

app = Flask(__name__)

@app.route('/')
def home():
    # Affiche la page web interactive
    return render_template('index.html')

@app.route('/save-coords', methods=['POST'])
def save_coords():
    # Récupère les coordonnées envoyées par l'interface web
    data = request.get_json()
    lat = data.get('latitude')
    lon = data.get('longitude')
    
    print(f"Coordonnées reçues du client -> Latitude: {lat}, Longitude: {lon}")

    try :
        # Appelle des scripts Python pour interroger les API
        environnement = API_environnement(lat, lon)
        meteo = API_meteo(lat, lon)
        nom_pokemon_en, nom_pokemon_fr = conversion_pokemon(environnement, meteo)
        pokemon_image_url = API_pokemon(nom_pokemon_en)
        if pokemon_image_url == "erreur":
            raise RuntimeError("Échec de l'API Pokémon (Image)") # forcer à passer au bloc Exception en cas d'erreur
        
        text = "Vous avez attrapez " + nom_pokemon_fr

        ajout_pokedex(nom_pokemon_en, pokemon_image_url)
        
        # On renvoie les données au format JSON à l'interface
        return jsonify({
            "status": "success", 
            "image_url": pokemon_image_url,
            "text": text
        })
    
    except Exception as e:
        print(f"Erreur lors de la génération du Pokémon : {e}")
        return jsonify({
            "status": "error",
            "image_url": "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/0.png",
            "text": "Aucun Pokémon n'a été trouvé ici !"
        })

@app.route('/pokedex')
def pokedex_page():
    # Affiche la page web du Pokédex avec l'état de chaque Pokémon.
    pokedex_data = charger_pokedex()
    return render_template('pokedex.html', pokedex=pokedex_data)

@app.route('/regles')
def regles_page():
    # Affiche la page des règles du jeu
    return render_template('regles.html')

@app.route('/credits')
def credits_page():
    # Affiche la page des crédits
    return render_template('credits.html')


if __name__ == '__main__':
    app.run(debug=True)