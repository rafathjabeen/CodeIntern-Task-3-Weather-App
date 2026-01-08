import requests

def get_weather(city, api_key):
    try:
        url = f"https://api.openweathermap.org/data/2.5/weather?q=London,uk&APPID=0615296fc48541cba336a47292f9cc41"
        response = requests.get(url)
        data = response.json()

        # Check if the response contains the expected keys
        if "main" in data and "weather" in data and "wind" in data:
            temperature = data['main']['temp']
            humidity = data['main']['humidity']
            wind_speed = data['wind']['speed']
            description = data['weather'][0]['description']

            print(f"\n🌤 Weather Report for {city}:")
            print("Temperature:", temperature, "°C")
            print("Humidity:", humidity, "%")
            print("Wind Speed:", wind_speed, "m/s")
            print("Description:", description.capitalize())
        else:
            print("❌ Unexpected response:", data)

    except requests.exceptions.RequestException as e:
        print("❌ Request failed:", e)

# ✅ Correct function call
get_weather("london", "0c52b3f0097b3a6dac7e5baba2152222")