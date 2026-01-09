import requests

# Replace YOUR_API_KEY with your OpenWeatherMap API key
API_KEY = "3262ff527472e1df2c036133e756a03a"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

def fetch_weather(city):
    """
    Fetch current weather data for a city using OpenWeatherMap API.
    Returns JSON data if successful, None if city not found.
    """
    params = {"q": city, "appid": API_KEY, "units": "metric"}
    response = requests.get(BASE_URL, params=params)
    
    if response.status_code == 200:
        return response.json()
    else:
        return None

