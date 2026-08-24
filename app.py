import os
import requests
from flask import Flask, render_template, request
from dotenv import load_dotenv

# Load the .env file from the same folder as this app.py file.
# override=True means: if an old API key is already in memory, replace it
# with the value currently saved in .env.
app_folder = os.path.dirname(os.path.abspath(__file__))
env_path = os.path.join(app_folder, ".env")
load_dotenv(env_path, override=True)

# Create the Flask app.
# Flask is the tool that lets this Python file talk to a web browser.
app = Flask(__name__)


def get_weather_for_city(city):
    """
    Ask OpenWeatherMap for weather data about one city.

    This function returns two values:
    - weather_info: a dictionary with weather details, or None if something went wrong
    - error_message: a string explaining the problem, or None if everything worked
    """

    # Get the API key from the .env file
    api_key = os.getenv("WEATHER_API_KEY")
    if api_key:
        api_key = api_key.strip()

    if not api_key:
        return None, "The API key is missing. Add WEATHER_API_KEY to your .env file."

    if api_key == "your_api_key_here":
        return None, "Replace your_api_key_here in the .env file with your real OpenWeatherMap API key."

    # This is the OpenWeatherMap endpoint (the web address that gives weather data).
    url = "https://api.openweathermap.org/data/2.5/weather"

    # These values are added to the URL as query parameters.
    # q is the city name.
    # appid is the API key.
    # units=metric means temperature in Celsius.
    request_parameters = {
        "q": city,
        "appid": api_key,
        "units": "metric"
    }

    # requests.get() sends an HTTP GET request to the weather API.
    # The response object contains the status code and the data that came back.
    try:
        response = requests.get(url, params=request_parameters, timeout=10)
    except requests.exceptions.RequestException:
        return None, "Could not connect to the weather service. Check your internet connection and try again."

    # Status codes tell us whether the request worked.
    # 401 means the API key is wrong.
    # 404 means the city was not found.
    # 200 means success.
    if response.status_code == 401:
        return None, "The API key is invalid. Check the WEATHER_API_KEY value in your .env file."

    if response.status_code == 404:
        return None, "City not found. Please check the spelling and try again."

    if response.status_code != 200:
        return None, "Something went wrong while getting the weather. Please try again."

    # response.json() turns the JSON text from the API into a Python dictionary.
    data = response.json()

    # OpenWeatherMap JSON looks similar to this:
    # {
    #     "name": "London",
    #     "sys": { "country": "GB" },
    #     "main": { "temp": 18.5, "humidity": 70 },
    #     "weather": [ { "description": "clear sky" } ],
    #     "wind": { "speed": 3.2 }
    # }
    #
    # data["main"] gets the inner dictionary.
    # data["main"]["temp"] gets the temperature number from that dictionary.

    city_name = data["name"]

    sys_info = data["sys"]
    country = sys_info["country"]

    main_info = data["main"]
    temperature = main_info["temp"]
    humidity = main_info["humidity"]

    weather_list = data["weather"]
    first_weather_item = weather_list[0]
    weather_condition = first_weather_item["description"]

    wind_info = data["wind"]
    wind_speed = wind_info["speed"]

    weather_info = {
        "city": city_name,
        "country": country,
        "temperature": temperature,
        "condition": weather_condition,
        "humidity": humidity,
        "wind_speed": wind_speed
    }

    return weather_info, None


# This route shows the home page when the user visits http://127.0.0.1:5000/
@app.route("/")
def home():
    # render_template looks in the templates folder and sends the HTML to the browser.
    return render_template("index.html", weather=None, error=None)


# This route runs when the user clicks Search.
# methods=["POST"] means this page only accepts form submissions, not a normal page visit.
@app.route("/weather", methods=["POST"])
def weather():
    # request.form gets the values that the HTML form sent.
    # "city" matches the name="city" attribute on the input in index.html.
    city = request.form.get("city")

    if city:
        city = city.strip()

    if not city:
        return render_template("index.html", weather=None, error="Please enter a city name.")

    weather_info, error_message = get_weather_for_city(city)

    # Flask sends weather_info and error_message to the HTML file.
    # In index.html, {{ weather.city }} can then display the city name.
    return render_template("index.html", weather=weather_info, error=error_message)


if __name__ == "__main__":
    # debug=True reloads the app when you change the code. Use this only while learning.
    app.run(debug=True)
