import requests
from langchain.tools import tool


@tool
def get_weather(city: str) -> str:
    """Get the current weather for a given city."""
    try:
        # Step 1: city name → coordinates
        geo = requests.get(
            "https://geocoding-api.open-meteo.com/v1/search",
            params={"name": city, "count": 1},
            timeout=5,
        )
        geo.raise_for_status()
        results = geo.json().get("results")

        if not results:
            return f"Could not find location for: {city}"

        lat, lon, name = results[0]["latitude"], results[0]["longitude"], results[0]["name"]

        # Step 2: coordinates → weather
        weather = requests.get(
            "https://api.open-meteo.com/v1/forecast",
            params={"latitude": lat, "longitude": lon, "current_weather": True},
            timeout=5,
        )
        weather.raise_for_status()
        current = weather.json()["current_weather"]

        return f"Weather in {name}: {current['temperature']}°C, wind speed {current['windspeed']} km/h."

    except requests.RequestException as e:
        return f"Weather API error: {e}"


@tool
def get_joke() -> str:
    """Get a random programming or general joke."""
    try:
        resp = requests.get(
            "https://v2.jokeapi.dev/joke/Any?type=single&blacklistFlags=nsfw",
            timeout=5,
        )
        resp.raise_for_status()
        data = resp.json()
        if data.get("error"):
            return f"Joke API error: {data.get('message', 'Unknown error')}"
        return data.get("joke", "No joke found.")

    except requests.RequestException as e:
        return f"Joke API error: {e}"


# List of tools passed to the LangChain agent
TOOLS = [get_weather, get_joke]
