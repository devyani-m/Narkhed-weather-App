import os
import time
import requests
from dotenv import load_dotenv

# Load the API key from the .env file
load_dotenv()
API_KEY = os.getenv("OPENWEATHER_API_KEY")

GEO_URL = "https://api.openweathermap.org/geo/1.0/direct"
CURRENT_URL = "https://api.openweathermap.org/data/2.5/weather"
FORECAST_URL = "https://api.openweathermap.org/data/2.5/forecast"

DEFAULT_CITY = "Narkhed"
DEFAULT_COUNTRY = "IN"
CACHE_SECONDS = 600  # Keep results for 10 minutes
weather_cache = {}


def get_json(url, params):
    """Send an API request and return its JSON response."""
    response = requests.get(url, params=params, timeout=15)

    if response.status_code == 401:
        raise ValueError("API key is invalid or not active yet. Check your key and try later.")
    if response.status_code == 404:
        raise ValueError("City not found. Please check the city name.")
    response.raise_for_status()
    return response.json()


def get_coordinates(city):
    """Find the latitude and longitude of a city."""
    results = get_json(
        GEO_URL,
        {"q": f"{city},IN", "limit": 1, "appid": API_KEY}
    )

    if not results:
        raise ValueError("City not found. Please enter another city name.")

    place = results[0]
    return place["lat"], place["lon"], place.get("name", city)


def get_weather(city):
    """Get current weather and a short forecast."""
    cache_key = city.strip().lower()
    now = time.time()

    if cache_key in weather_cache:
        saved_time, saved_data = weather_cache[cache_key]
        if now - saved_time < CACHE_SECONDS:
            return saved_data

    lat, lon, place_name = get_coordinates(city)

    current = get_json(
        CURRENT_URL,
        {"lat": lat, "lon": lon, "units": "metric", "appid": API_KEY}
    )

    forecast = get_json(
        FORECAST_URL,
        {"lat": lat, "lon": lon, "units": "metric", "appid": API_KEY}
    )

    result = {
        "place": place_name,
        "temperature": current["main"]["temp"],
        "feels_like": current["main"]["feels_like"],
        "humidity": current["main"]["humidity"],
        "description": current["weather"][0]["description"].title(),
        "wind": current["wind"]["speed"],
        "forecast": forecast["list"][:3]
    }

    weather_cache[cache_key] = (now, result)
    return result


def display_weather(data):
    """Display the weather in a clear terminal format."""
    print("\n" + "=" * 42)
    print(f"       LIVE WEATHER - {data['place'].upper()}")
    print("=" * 42)
    print(f"Temperature : {data['temperature']:.1f} °C")
    print(f"Feels like  : {data['feels_like']:.1f} °C")
    print(f"Humidity    : {data['humidity']}%")
    print(f"Condition   : {data['description']}")
    print(f"Wind speed  : {data['wind']} m/s")

    print("\nSHORT FORECAST (next 3 time slots)")
    print("-" * 42)
    for item in data["forecast"]:
        date_time = item["dt_txt"]
        temp = item["main"]["temp"]
        condition = item["weather"][0]["description"].title()
        print(f"{date_time} | {temp:.1f} °C | {condition}")

    print("=" * 42)


def main():
    print("WELCOME TO NARKHED WEATHER APP")

    if not API_KEY:
        print("\nAPI key not found!")
        print("Create a .env file and add your OpenWeather API key.")
        return

    while True:
        city = input(f"\nEnter city name [default: {DEFAULT_CITY}] (or q to quit): ").strip()

        if city.lower() == "q":
            print("Thank you for using the Weather App!")
            break

        if not city:
            city = DEFAULT_CITY

        try:
            weather_data = get_weather(city)
            display_weather(weather_data)
        except requests.exceptions.Timeout:
            print("Request timed out. Please check your internet and try again.")
        except requests.exceptions.ConnectionError:
            print("Connection error. Please check your internet connection.")
        except requests.exceptions.HTTPError as error:
            print(f"Weather service error: {error}")
        except (ValueError, KeyError, IndexError) as error:
            print(f"Unable to get weather: {error}")
        except requests.exceptions.RequestException as error:
            print(f"Network/API error: {error}")


if __name__ == "__main__":
    main()
