from flask import Flask, render_template, request
import requests

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home() :

    temperature = None
    city = None
    error = None

    if request.method == "POST":
        print("POST METHOD")
        city = request.form.get("city")

        geo_url = "https://geocoding-api.open-meteo.com/v1/search"

        geo_response = requests.get(
            geo_url,
            params={"name": city, "count": 1},
            timeout=10
        )

        geo_data = geo_response.json()

        if geo_data.get("results"):

            location = geo_data["results"][0]

            lat = location["latitude"]
            lon = location["longitude"]

            weather_url = "https://api.open-meteo.com/v1/forecast"

            weather_response = requests.get(
                weather_url,
                params={
                    "latitude": lat,
                    "longitude": lon,
                    "current": "temperature_2m"
                },
                timeout=10
            )

            weather_data = weather_response.json()

            temperature = weather_data["current"]["temperature_2m"]
            city = location["name"]

        else:
            error = "City not found!"

        return render_template(
            "index.html",
            temperature=temperature,
            city=city,
            error=error
        )
    elif request.method == 'GET' : 
        print("GET METHOD")
        return render_template(
            "index.html",
            temperature=temperature,
            city=city,
            error=error
        )

if __name__ == "__main__":
    app.run(debug=True)
