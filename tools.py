import requests
from langchain_core.tools import tool
from tenacity import retry, stop_after_attempt, wait_exponential

@tool(parse_docstring=True)
def get_coordinates(city: str) -> dict:
    """Dado el nombre de una ciudad, devuelve sus coordenadas geográficas.

    Args:
        city: Nombre de la ciudad de la que se quieren obtener las coordenadas (ej: Montevideo).
    """
    print(f"Calling get_coordinates tool: {city}")
    if not city:
        return {"error": "city is required"}

    city_encoded = city.strip().replace(" ", "+")
    url = (
        f"https://geocoding-api.open-meteo.com/v1/search"
        f"?name={city_encoded}&count=1&language=es&format=json"
    )

    @retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=1, max=8))
    def _call() -> dict:
        response = requests.get(url, timeout=30)
        response.raise_for_status()
        return response.json()

    try:
        return _call()
    except Exception as e:
        return {"error": f"No se pudieron obtener coordenadas para '{city}': {e}"}


@tool(parse_docstring=True)
def get_weather(lat: str, lon: str) -> dict:
    """Dadas las coordenadas de un lugar, obtiene el clima actual.

    Args:
        lat: Latitud de la ciudad obtenida con get_coordinates.
        lon: Longitud de la ciudad obtenida con get_coordinates.
    """
    print(f"Calling get_weather tool: lat={lat}, lon={lon}")
    if not lat or not lon:
        return {"error": "latitude and longitude are required"}

    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": lat,
        "longitude": lon,
        "current_weather": True,
        "timezone": "auto",
    }

    @retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=1, max=8))
    def _call() -> dict:
        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()
        return response.json()

    try:
        return _call()
    except Exception as e:
        return {"error": f"No se pudo obtener el clima para lat={lat}, lon={lon}: {e}"}

def build_tools() -> list:
    return [get_coordinates, get_weather]
