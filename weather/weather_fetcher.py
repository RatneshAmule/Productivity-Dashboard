import requests

def get_weather(city, api_key):
    try:
        url = f"http://api.openweathermap.org/data/2.5/weather?q=Bhopal&appid=c1c144004d3e4ee5468e618e40675e2d&units=metric"
        res = requests.get(url)
        data = res.json()
        if data["cod"] != 200:
            return "Error fetching weather"

        temp = data["main"]["temp"]
        desc = data["weather"][0]["description"].capitalize()
        return f"{city}: {temp}°C, {desc}"
    except:
        return "Weather fetch failed"
