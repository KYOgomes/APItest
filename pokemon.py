import requests


def fetch_data(endpoint):
    response = requests.get(f"https://pokeapi.co/api/v2/{endpoint}")
    return response.json()

# Busca os 151 primeiros Pokémons (1º geração)
pokemons = fetch_data("pokemon?limit=151")
#salva todos pokemons tipo fantasma
ghost_pokemons = fetch_data("type/ghost")


#cabeçalho
print("Nome".ljust(15), "| Letras | Geração")
print("-" * 40)


for entry in ghost_pokemons["pokemon"]:
    nome = entry["pokemon"]["name"]
    url = entry["pokemon"]["url"]

    try:
       
        details = requests.get(url).json()
        species_url = details["species"]["url"]

        
        species_data = requests.get(species_url).json()
        generation = species_data["generation"]["name"]
       
        if len(nome) >= 7:
            print(f"{nome:<15} | {len(nome):>6} | {generation}")
        else:
            None

    except Exception as e:
        print(f"Erro ao buscar dados de {nome}: {e}")


for pokemon in pokemons["results"]:
    nome = pokemon["name"]
    url = pokemon["url"]

    try:
        details = requests.get(url).json()
        species_url = details["species"]["url"]

        
        species_data = requests.get(species_url).json()
        generation = species_data["generation"]["name"]

       
        print(f"{nome:<15} | {len(nome):>6} | {generation}")

    except Exception as e:
        print(f"Erro ao buscar dados de {nome}: {e}")
