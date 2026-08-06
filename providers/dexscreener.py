import requests

def get_pairs():

    url = "https://api.dexscreener.com/latest/dex/search?q=bsc"

    response = requests.get(url)

    data = response.json()

    return data.get("pairs", [])