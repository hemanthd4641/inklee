import requests

class GeocodingError(Exception):
    pass

def get_coordinates(place):
    """
    Use Nominatim API to get coordinates for a place.
    Returns: (lat, lon) as floats, or None if not found.
    """
    url = "https://nominatim.openstreetmap.org/search"
    params = {
        "q": place,
        "format": "json",
        "limit": 1
    }
    try:
        resp = requests.get(url, params=params, timeout=10, headers={"User-Agent": "tourism-planner/1.0"})
        resp.raise_for_status()
        data = resp.json()
        if not data:
            return None
        lat = float(data[0]["lat"])
        lon = float(data[0]["lon"])
        return lat, lon
    except Exception as e:
        raise GeocodingError(str(e))
