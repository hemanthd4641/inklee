import requests

class WeatherError(Exception):
    pass

def get_weather(lat, lon):
    """
    Use Open-Meteo API to get current weather and precipitation probability.
    Returns: dict with temperature and precipitation probability, or raises WeatherError.
    """
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": lat,
        "longitude": lon,
        "current_weather": "true",
        "hourly": "temperature_2m,precipitation_probability"
    }
    try:
        resp = requests.get(url, params=params, timeout=10)
        resp.raise_for_status()
        data = resp.json()
        current = data.get("current_weather", {})
        temp = current.get("temperature")
        # Use first hour's precipitation probability if available
        precip = None
        if "hourly" in data and "precipitation_probability" in data["hourly"]:
            precip = data["hourly"]["precipitation_probability"][0]
        return {"temperature": temp, "precipitation_probability": precip}
    except Exception as e:
        raise WeatherError(str(e))
