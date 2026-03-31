from flask import Flask, render_template, request
import requests

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/weatherapp', methods=['POST'])
def weatherapp():
    url = 'https://api.openweathermap.org/data/2.5/weather'

    params = {
        'q': request.form['city'],
        'appid': 'e193b48013b541dde160bac3703aad42'
    }

    response = requests.get(url, params=params)
    data = response.json()

    weather_info = {
        "city": data["name"],
        "temperature": round(data["main"]["temp"] - 273.15, 2),
        "feels_like": round(data["main"]["feels_like"] - 273.15, 2),
        "humidity": data["main"]["humidity"],
        "description": data["weather"][0]["description"]
    }

    return render_template('weather.html', weather=weather_info)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5003)

