import requests

def get_quote():
    try:
        res = requests.get("https://zenquotes.io/api/random")
        data = res.json()
        return f"💬 {data[0]['q']} — {data[0]['a']}"
    except:
        return "Couldn't fetch quote."
