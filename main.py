import os
import requests
from dotenv import load_dotenv

load_dotenv()

OPEN_METEO_URL = "https://api.open-meteo.com/v1/forecast"
OPENWEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"
DEFAULT_CITY = "Mangaluru"


def fetch_open_meteo():
    params = {
        "latitude": 12.9141,
        "longitude": 74.8560,
        "current": "temperature_2m,relative_humidity_2m,wind_speed_10m",
        "timezone": "auto",
    }

    try:
        response = requests.get(OPEN_METEO_URL, params=params, timeout=10)
    except requests.exceptions.RequestException:
        print("Could not reach Open-Meteo. Check your internet connection.")
        return

    if response.status_code != 200:
        print(f"Open-Meteo returned status code {response.status_code}.")
        return

    data = response.json()
    current = data.get("current", {})
    units = data.get("current_units", {})

    print("\n--- Open-Meteo (Public API, No Key) ---")
    print(f"Location    : {DEFAULT_CITY} (12.9141, 74.8560)")
    print(f"Time        : {current.get('time', 'N/A')}")
    print(f"Temperature : {current.get('temperature_2m', 'N/A')} {units.get('temperature_2m', '°C')}")
    print(f"Humidity    : {current.get('relative_humidity_2m', 'N/A')}{units.get('relative_humidity_2m', '%')}")
    print(f"Wind Speed  : {current.get('wind_speed_10m', 'N/A')} {units.get('wind_speed_10m', 'km/h')}")


def fetch_openweather(city=DEFAULT_CITY):
    api_key = os.getenv("OPENWEATHER_API_KEY")

    if not api_key or api_key == "paste_your_real_key_here" or api_key == "your_openweather_api_key_here":
        print("\nOPENWEATHER_API_KEY is missing or still a placeholder in .env.")
        return

    params = {
        "q": city,
        "appid": api_key,
        "units": "metric",
    }

    try:
        response = requests.get(OPENWEATHER_URL, params=params, timeout=10)
    except requests.exceptions.RequestException:
        print("Could not reach OpenWeather. Check your internet connection.")
        return

    if response.status_code == 401:
        print("\nOpenWeather returned 401 (key invalid or still activating — new keys can take up to 2 hours).")
        return
    if response.status_code == 404:
        print(f"\nCity '{city}' was not found.")
        return
    if response.status_code != 200:
        print(f"\nOpenWeather returned status code {response.status_code}.")
        return

    data = response.json()
    main = data.get("main", {})
    wind = data.get("wind", {})
    weather_list = data.get("weather") or [{}]
    condition = weather_list[0].get("description", "N/A").capitalize()

    print("\n--- OpenWeather (Bonus Task, API Key from .env) ---")
    print(f"City        : {data.get('name', city)}")
    print(f"Condition   : {condition}")
    print(f"Temperature : {main.get('temp', 'N/A')} °C (feels like {main.get('feels_like', 'N/A')} °C)")
    print(f"Humidity    : {main.get('humidity', 'N/A')}%")
    print(f"Wind Speed  : {wind.get('speed', 'N/A')} m/s")


def main():
    print("=== Real-Time Weather CLI ===")
    print("1. Open-Meteo (Public API - no key)")
    print("2. OpenWeather (Bonus - API key from .env)")
    print("3. Run both")

    choice = input("Choose an option (1/2/3): ").strip()

    if choice == "1":
        fetch_open_meteo()
    elif choice == "2":
        city = input(f"Enter city [{DEFAULT_CITY}]: ").strip() or DEFAULT_CITY
        fetch_openweather(city)
    elif choice == "3":
        city = input(f"Enter city for OpenWeather [{DEFAULT_CITY}]: ").strip() or DEFAULT_CITY
        fetch_open_meteo()
        fetch_openweather(city)
    else:
        print("Invalid choice. Run again and enter 1, 2, or 3.")


if __name__ == "__main__":
    main()