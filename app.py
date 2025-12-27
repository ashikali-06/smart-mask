from flask import Flask, request, jsonify
from flask_cors import CORS
import requests

app = Flask(__name__)
CORS(app)   # allow frontend to call backend

AQI_TOKEN = "50f4396be1b52b2a341a8bddb8b1304c7bcae47e"

def get_status(aqi):
    if aqi <= 50:
        return "Good"
    elif aqi <= 100:
        return "Moderate"
    elif aqi <= 150:
        return "Unhealthy (Sensitive)"
    elif aqi <= 200:
        return "Unhealthy"
    elif aqi <= 300:
        return "Very Unhealthy"
    else:
        return "Hazardous"
@app.route("/")
def home():
    return "backend is running..."


@app.route("/aqi")
def aqi():
    lat = request.args.get("lat")
    lon = request.args.get("lon")

    if not lat or not lon:
        return jsonify({"error": "lat and lon required"}), 400

    url = f"https://api.waqi.info/feed/geo:{lat};{lon}/?token={AQI_TOKEN}"
    res = requests.get(url).json()

    data = res.get("data", {})
    iaqi = data.get("iaqi", {})

    aqi_value = data.get("aqi", "--")

    return jsonify({
        "aqi": aqi_value,
        "pm25": iaqi.get("pm25", {}).get("v", "--"),
        "pm10": iaqi.get("pm10", {}).get("v", "--"),
        "status": get_status(aqi_value) if isinstance(aqi_value, int) else "--"
    })

if __name__ == "__main__":
    app.run(debug=True)
