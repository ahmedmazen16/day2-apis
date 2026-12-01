"""Fetch the current weather for a city from the free Open-Meteo API."""
import requests

API_URL = "https://api.open-meteo.com/v1/forecast"

CITIES: dict[str, tuple[float, float]] = {
    "cairo": (30.04, 31.24),
    "berlin": (52.52, 13.41),
    "dubai": (25.20, 55.27),
}


def get_weather(lat: float, lon: float) -> dict:
    params = {
        "latitude": lat,
        "longitude": lon,
        "current": "temperature_2m,wind_speed_10m,relative_humidity_2m",
    }
    response = requests.get(API_URL, params=params, timeout=10)
    response.raise_for_status()  # turns 4xx/5xx into an exception
    return response.json()


def main() -> None:
    city = input(f"City ({', '.join(CITIES)}): ").strip().lower()
    if city not in CITIES:
        print(f"Sorry, I only know: {', '.join(CITIES)}")
        return
    lat, lon = CITIES[city]
    try:
        data = get_weather(lat, lon)
    except requests.exceptions.Timeout:
        print("The weather service took too long to answer. Try again.")
        return
    except requests.exceptions.RequestException as e:
        print(f"Request failed: {e}")
        return

    current = data["current"]
    units = data["current_units"]
    print(f"\nWeather in {city.title()} right now:")
    print(f"  Temperature: {current['temperature_2m']}{units['temperature_2m']}")
    print(f"  Humidity:    {current['relative_humidity_2m']}{units['relative_humidity_2m']}")
    print(f"  Wind speed:  {current['wind_speed_10m']} {units['wind_speed_10m']}")


if __name__ == "__main__":
    main()