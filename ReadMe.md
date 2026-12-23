# Projet d'interopérabilité : jeu Pokémon


- **Version du projet** : v1.0
- **Dernière mise à jour** : 20 décembre 2026

## 1. Présentation du projet

L’objectif du projet est d’utiliser les données géographiques du monde ainsi que l’interopérabilité afin de réaliser un jeu Pokémon. Concrètement, l’utilisateur devra choisir un point GPS sur une carte du monde interactive. En fonction de l’environnement et de la météo actuelle de ce point, un Pokémon apparaîtra et il pourra le capturer afin de l’enregistrer dans son Pokédex. 
Le jeu contient un total de 84 Pokémons, 10 environnements et 9 catégories de météo. Chaque environnement possède un Pokémon légendaire très rare. De plus, il existe un environnement secret, l’environnement « Nuage ».

Ce projet est réalisé dans le cadre d'un cours à des fins pédagogiques. Il sera passé en privé une fois le cours terminé.

## 2. Règles du jeu

- Sélectionnez un lieu (point GPS) sur une carte interactive.
- Selon l’environnement et la météo du lieu, un Pokémon apparait et vous pouvez le capturer.
- Les Pokémon capturés apparaissent dans votre Pokédex.
- L'objectif est de capturer les 84 Pokémon du jeu.

## 3. Services utilisés

| Service | Rôle dans le projet | Documentation |
| --- | --- | --- |
| API Esri / Sentinel-2 Land Cover | Déterminer le type d’environnement à partir des coordonnées GPS | https://developers.arcgis.com/rest/services-reference/enterprise/identify-image-service/ |
| API Open-Meteo | Obtenir la météo actuelle du lieu sélectionné | https://open-meteo.com/en/docs |
| API PokéAPI | Récupérer l’image du Pokémon à partir de son nom | https://pokeapi.co/v2 |
| OpenLayers | Bibliothèque JavaScript qui permet de gérer l'affichage et les interactions avec la carte | https://openlayers.org/en/v8.2.0/apidoc/ |
| Tuiles d'imagerie satellite d'Esri | Fournit les images du monde pour afficher la carte interactive dans l'interface | https://developers.arcgis.com/rest/services-reference/enterprise/map-tile/ |
| Flask (`app.py`) | Permet de lancer un serveur en local pour déployer le jeu. Il va également permettre l'échange de données entre l'interface et les scripts Python | https://flask.palletsprojects.com/en/stable/quickstart/ |
| FastAPI (`api.py`) | Permet d'interroger le jeu via une API sans passer par l'interface | https://fastapi.tiangolo.com/fr/tutorial/first-steps/ |

## 4. Prérequis

- Python : projet testé avec la version 3.14.4.
- `pip` disponible pour cette installation de Python.
- Une connexion Internet pour les API et la carte du monde.
- Un navigateur web.

## 5. Installation

Télécharger et décompresser le projet, puis ouvrir un terminal dans le dossier `jeu_pokemon_heg` qui contient le fichier `app.py`. Attention, après avoir décompressé le zip, il se peut qu'il y ait un dossier `jeu_pokemon_heg` dans le dossier `jeu_pokemon_heg`. Dans ce cas, ouvrez le dossier le plus bas.

Installer ensuite les modules Python nécessaires :

**Windows (PowerShell)**

```powershell
py -m pip install -r requirements.txt
```

Dans Visual Studio Code, ces commandes peuvent être saisies dans le menu **Terminal → Nouveau terminal**. Vérifier que le terminal est ouvert dans le dossier du projet.

## 6. Lancement du jeu

Depuis le dossier du projet, lancer le serveur Flask :

**Windows (PowerShell)**

```powershell
py app.py
```

Dans Visual Studio Code, il suffit de run le script app.py.

Ouvrir ensuite <http://127.0.0.1:5000> dans le navigateur. Pour arrêter le serveur, utiliser `Ctrl+C` dans le terminal ou supprimer le terminal.

## 7. Utilisation de l’API FastAPI (facultatif)

L’interface Flask fonctionne sans démarrer ce second serveur. Cette option n'est pas nécessaire pour jouer au jeu, mais permet d'interroger le jeu via une API, sans passer par l'interface graphique. Cela peut être utile pour effectuer des tests. Pour lancer séparément l’API du jeu :

**Windows (PowerShell)**

```powershell
py -m uvicorn api:app --reload
```

Documentation interactive : <http://127.0.0.1:8000/docs>.

| Méthode | Chemin | Rôle |
| --- | --- | --- |
| GET | `/` | Afficher un message d’accueil |
| POST | `/capturer?latitude=…&longitude=…` | Capturer un Pokémon et l’enregistrer dans le Pokédex |
| GET | `/pokedex` | Consulter le Pokédex au format JSON |

Attention : tester une capture via l'API modifie également `pokedex.json`.

## 8. Alternative d'installation avec Docker

Télécharger et décompresser le projet, puis ouvrir un terminal dans le dossier `jeu_pokemon_heg` qui contient le fichier `app.py`. Attention, après avoir décompressé le zip, il se peut qu'il y ait un dossier `jeu_pokemon_heg` dans le dossier `jeu_pokemon_heg`. Dans ce cas, ouvrez le dossier le plus bas. Effectuer ensuite la commande suivante :

**Windows (PowerShell)**

```powershell
docker compose -f docker/compose.yaml up --build
```
Ouvrir ensuite <http://127.0.0.1:5000> dans le navigateur pour accéder au jeu et <http://127.0.0.1:8000/docs#/> pour accéder à l'API. Pour arrêter le serveur, utiliser `Ctrl+C` dans le terminal ou arrêter le conteneur dans l'interface Docker.


## 9. Organisation des fichiers

| Fichier / dossier | Rôle |
| --- | --- |
| `app.py` | Script principal qui lance le serveur Flask local et qui fait appel aux autres scripts pour gérer le circuit des données |
| `api.py` | Permet de lancer l’API FastAPI du jeu |
| `API_environnement.py` | Interroge l'API de Esri Land Cover pour un point GPS et retourne le type d'environnement pour ce point |
| `API_meteo.py` | Interroge l'API de Open-Meteo pour un point GPS et retourne la météo actuelle pour ce point |
| `API_pokemon.py` | Interroge l'API de pokeAPI pour un nom de Pokémon et retourne l'image (sprite home) de ce Pokémon |
| `BDD_conversion_pokemon.py` | Retourne un nom de Pokémon en fonction de l’environnement et de la météo |
| `conversion_pokemon.json` | Table des correspondances : un environnement + une météo = un Pokémon |
| `pokedex.py` | Contient des fonctions pour ajouter des Pokémon dans le Pokedex |
| `pokedex.json` | Répertorie les Pokémon capturés et les Pokémon manquants |
| `requirements.txt` | Dépendances Python externes à installer |
| `templates/` | Contient les pages HTML de l’interface |
| `docker/` | Contient les fichiers nécessaires pour déployer le jeu avec Docker |

## 10. Tests et limites

- Les vesrions suivantes des librairies Python ont été testées : requests v2.34.0 ; Flask v3.1.3 ; fastapi v0.163.0 ; uvicorn v0.54.0
- Navigateur : le jeu fonctionne correctement sur Chrome et Edge. En revanche, un petit bug a constaté avec le navigateur Firefox. En effet, bien que le jeu fonctionne, les images de Pokémon lors de la capture apparaissent avec un petit délai de chargement. Les autres navigateurs n’ont pas été testé.
- Système d'exploitation : le jeu a été testé sur Windows. Les autres systèmes d'exploitation n'ont pas été testés.
- Les images satellites fournies par Esri ne disposent pas de la même précision sur l'ensemble du monde. En particulier, les océans et l'Antarctique disposent d'images moins précises. Ainsi, un bug apparait si le joueur zoome trop dans ces zones.
- Les images satellites fournies par Esri sont utilisables gratuitement mais ne sont pas sous licence libre. Ainsi, une version de carte 100% libre utilisant OpenStreetMap a également été implémentée dans le jeu. En cas de problème avec les images satellite, il faut aller dans le fichier index.html et remplacer l'URL de la ligne 110 par celle-ci : https://tile.openstreetmap.org/{z}/{x}/{y}.png. Cela corrige également le bug lié au zoom.

## 11. Crédits et licences

- Licence du projet : le code du jeu est sous licence MIT.
- Visuelle de la carte du monde : images satellites fournies par Esri World Imagery.
- Données d'environnement : les données d'environnement sont fournies par Esri | Sentinel-2 Land Cover Explorer un service proposé par Esri and Impact Observatory. Données sous licence CC-BY-4.0.
- Données météo : les données météo sont fournies par Open-Meteo.com. Données sous licence CC-BY-4.0.
- Données Pokémon : les données Pokémon sont fournies par PokéAPI. Données sous licence BSD 3-Clause "New" or "Revised". Copyright (c) © 2013–2023 Paul Hallett and PokéAPI contributors (https://github.com/PokeAPI/pokeapi#contributing). Les Pokémon sont des marques commerciales de Nintendo.

Ce projet est un jeu non commercial réalisé dans le cadre d'un cours à des fins pédagogiques. Tous les droits des Pokémon appartiennent à leurs propriétaires respectifs (Nintendo / Game Freak / The Pokémon Company).
