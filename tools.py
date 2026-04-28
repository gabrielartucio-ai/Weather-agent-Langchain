import requests
from langchain.tools import tool

class Tools:

    @staticmethod
    @tool
    def get_coordinates(city: str) -> dict:
        """Dado el nombre de una ciudad, obtiene sus coordenadas: latitud y longitud."""
        print(f"[WeatherTools] get_coordinates: {city}")
        if not city:
            return {"error": "city is required"}

        city_encoded = city.strip().replace(" ", "+")
        url = (
            f"https://geocoding-api.open-meteo.com/v1/search"
            f"?name={city_encoded}&count=1&language=es&format=json"
        )
        try:
            response = requests.get(url, timeout=30)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"[WeatherTools] Error en get_coordinates para '{city}': {e}")
            return {"error": f"No se pudieron obtener coordenadas para '{city}'"}

    @staticmethod
    @tool
    def get_weather_api(lat: str, long: str) -> dict:
        """Dadas las coordenadas de un lugar (latitud y longitud), obtiene el clima actual."""
        print(f"[WeatherTools] get_weather_api: lat={lat}, lon={long}")
        if not lat or not long:
            return {"error": "latitude and longitude are required"}

        url = "https://api.open-meteo.com/v1/forecast"
        params = {
            "latitude": lat,
            "longitude": long,
            "current_weather": "true",
            "timezone": "auto",
        }
        try:
            response = requests.get(url, params=params, timeout=30)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"[WeatherTools] Error en get_weather_api lat={lat} lon={long}: {e}")
            return {"error": f"No se pudo obtener el clima para lat={lat}, lon={long}"}

    @classmethod
    def as_list(cls) -> list:
        """Retorna la lista de tools lista para pasarle al agente."""
        return [cls.get_coordinates, cls.get_weather_api]

