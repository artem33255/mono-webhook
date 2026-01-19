from flask import Flask, request
import requests

app = Flask(__name__)

MONO_API_TOKEN = "u6UzFUmmHxliVZKAg6Ph9AEcoex-rQBw0hZjQMidj24w"  # твій Monobank токен
MAKE_WEBHOOK_URL = "https://hook.eu2.make.com/ioatvalc28gch9y6whun9ufhjygq2"

@app.route("/", methods=["GET", "POST"])
def webhook():
    if request.method == "GET":
        return "OK", 200
    elif request.method == "POST":
        data = request.get_json()
        requests.post(MAKE_WEBHOOK_URL, json=data)
        return "OK", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
