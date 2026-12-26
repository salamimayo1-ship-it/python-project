#get some pokemon details
import requests as rq
url = "https://pokeapi.co/api/v2/pokemon?limit=50"
response = rq.get(url).json()
response_result = response["results"]
records = []

def results():
    for get_result in response_result:
        pokemon = rq.get(get_result["url"]).json()
        species_url = rq.get(pokemon["species"]["url"]).json()
        abilities_url = rq.get(pokemon["abilities"][0]["ability"]["url"]).json()


        records.append({"No": pokemon["id"],
                        "Name": pokemon["name"],
                        "Base_experience": pokemon["base_experience"],
                        "Height": pokemon["height"],
                        "Weight": pokemon["weight"],
                        "is_legendary": species_url["is_legendary"],
                        "is_main_series": abilities_url["is_main_series"]})
    return records
