import requests

def get_pokemon_data(name):
    species_url = f"https://pokeapi.co/api/v2/pokemon-species/{name}"
    data_url = f"https://pokeapi.co/api/v2/pokemon/{name}"

    species = requests.get(species_url).json()
    data = requests.get(data_url).json()

    return {
        "name": name,
        "types": [t['type']['name'] for t in data['types']],
        "abilities": [a['ability']['name'] for a in data['abilities'] if not a['is_hidden']],
        "hidden_ability": next((a['ability']['name'] for a in data['abilities'] if a['is_hidden']), None),
        "moves": [{
            "name": m['move']['name'],
            "method": m['version_group_details'][0]['move_learn_method']['name'],
            "level": m['version_group_details'][0]['level_learned_at']
        } for m in data['moves'] if m['version_group_details']],
        "egg_groups": [g['name'] for g in species['egg_groups']],
        "shape": species['shape']['name']
    }