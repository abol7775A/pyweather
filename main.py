
import requests

def get_weather(city):
    try:
        # پیدا کردن مختصات شهر
        geo_url = "https://geocoding-api.open-meteo.com/v1/search"

        geo_response = requests.get(
            geo_url,
            params={"name": city, "count": 1, "language": "en"},
            timeout=10
        )
        geo_response.raise_for_status()

        locations = geo_response.json().get("results", [])

        if not locations:
            print("City not found!")
            return

        location = locations[0]
        latitude = location["latitude"]
        longitude = location["longitude"]

        # دریافت اطلاعات آب‌وهوا
        weather_url = "https://api.open-meteo.com/v1/forecast"

        response = requests.get(
            weather_url,
            params={
                "latitude": latitude,
                "longitude": longitude,
                "current": "temperature_2m,relative_humidity_2m,"
                           "wind_speed_10m,weather_code"
            },
            timeout=10
        )
        response.raise_for_status()

        data = response.json()["current"]

        print("\n" + "=" * 35)
        print("       🌤️ PYWEATHER")
        print("=" * 35)

        print(f"City: {location['name']}")
        print(f"Country: {location.get('country', 'Unknown')}")
        print(f"Temperature: {data['temperature_2m']} °C")
        print(f"Humidity: {data['relative_humidity_2m']}%")
        print(f"Wind Speed: {data['wind_speed_10m']} km/h")
        print(f"Weather Code: {data['weather_code']}")

        print("=" * 35)

    except requests.RequestException:
        print("Connection error. Check your internet.")
    except (KeyError, ValueError):
        print("Could not read weather information.")


print("🌍 Welcome to PyWeather!")

city = input("Enter city name: ").strip()

if city:
    get_weather(city)
else:
    print("Please enter a city name.")
