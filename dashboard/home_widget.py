import tkinter as tk
from weather.weather_fetcher import get_weather
from quotes.quote_api import get_quote

def show_home_widget(username, Bhopal, c1c144004d3e4ee5468e618e40675e2d):
    win = tk.Toplevel()
    win.title("🌤️ Daily Dashboard")
    win.geometry("400x300")

    weather = get_weather("Bhopal", "c1c144004d3e4ee5468e618e40675e2d")
    quote = get_quote()

    tk.Label(win, text=f"Welcome, {username}!", font=("Arial", 14, "bold")).pack(pady=10)
    tk.Label(win, text="🌦️ Weather Info:", font=("Arial", 12)).pack()
    tk.Label(win, text=weather).pack(pady=5)

    tk.Label(win, text="🌟 Quote of the Day:", font=("Arial", 12)).pack(pady=10)
    tk.Message(win, text=quote, width=350).pack()

    tk.Button(win, text="Close", command=win.destroy).pack(pady=10)
