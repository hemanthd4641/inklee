import requests

class PlacesError(Exception):
    pass

def get_places(lat, lon):
    """
    Use Overpass API to get up to 5 tourist places near the coordinates.
    Returns: list of place names (max 5).
    """
    overpass_url = "https://overpass-api.de/api/interpreter"
    query = f"""
    [out:json][timeout:15];
    (
      node["tourism"](around:10000,{lat},{lon});
      node["historic"](around:10000,{lat},{lon});
      node["leisure"="park"](around:10000,{lat},{lon});
      node["museum"](around:10000,{lat},{lon});
      node["viewpoint"](around:10000,{lat},{lon});
    );
    out center 5;
    """
    try:
        resp = requests.post(overpass_url, data={"data": query}, timeout=20)
        resp.raise_for_status()
        data = resp.json()
        elements = data.get("elements", [])
        names = []
        for el in elements:
            name = el.get("tags", {}).get("name")
            if name:
                names.append(name)
            if len(names) >= 5:
                break
        return names
    except Exception as e:
        raise PlacesError(str(e))
