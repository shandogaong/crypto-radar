import requests

URL="https://api.geckoterminal.com/api/v2/networks/bsc/trending_pools"

def get_trending_pools():
    r=requests.get(URL,timeout=30)
    r.raise_for_status()
    data=r.json()
    return data.get("data",[])
