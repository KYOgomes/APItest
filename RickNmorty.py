
import requests



def fetch_data(endpoint):
    response = requests.get(f"https://rickandmortyapi.com/api/{endpoint}")
    return response.json()


characters = fetch_data("character?limit=200")
print(characters)

for character in characters["results"]:
    print(character["name"], "-", character["status"])

