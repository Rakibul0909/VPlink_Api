import requests

API_KEY = "1c78b01974f8fbaf6df0e924581b7908dec68830"
BASE_URL = "https://vplink.in/api"

def create_shortlink(long_url):
    params = {
        "api": API_KEY,
        "url": long_url
    }

    response = requests.get(BASE_URL, params=params)

    try:
        return response.json()
    except:
        return response.text

# Test
print(create_shortlink("https://google.com"))
