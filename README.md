# Simple Weather App

This is a beginner Python project. You type a city name in the browser, Flask sends that city to the OpenWeatherMap API, and the page shows the current weather.

## What this project does

1. You open the app in a web browser.
2. You enter a city, such as `London`.
3. You click **Search**.
4. Flask receives the city name.
5. Python uses `requests` to call the OpenWeatherMap API.
6. The API sends weather data back as JSON.
7. Python reads the JSON and picks out city, country, temperature, condition, humidity, and wind speed.
8. Flask sends those values to the HTML page.
9. You see the weather on the page.

## Technologies used

- **Python**: the programming language
- **Flask**: lets Python talk to a web browser
- **HTML**: the page structure (form, input, button)
- **CSS**: simple styling so the page is readable
- **requests**: makes the API call
- **python-dotenv**: loads the API key from the `.env` file
- **OpenWeatherMap API**: the weather data source

## Installation

1. Open a terminal in this project folder.
2. Create a virtual environment (optional, but recommended):

```bash
python -m venv venv
```

3. Activate it:

- Windows (PowerShell): `.\venv\Scripts\Activate.ps1`
- macOS / Linux: `source venv/bin/activate`

4. Install the packages:

```bash
pip install -r requirements.txt
```

## API key setup

The weather API needs a secret key. We do **not** put that key in `app.py`.

1. Create a free account at [OpenWeatherMap](https://openweathermap.org/).
2. Go to API keys and copy your key.
3. Open the `.env` file in this folder.
4. Replace the placeholder:

```
WEATHER_API_KEY=your_api_key_here
```

with:

```
WEATHER_API_KEY=paste_your_real_key_here
```

Do not add spaces around the `=` sign.

New OpenWeatherMap keys can take a little time before they start working.

## Running the project

In the project folder, run:

```bash
python app.py
```

Then open a browser and go to:

```
http://127.0.0.1:5000/
```

Enter a city and click Search.

## Project structure

```
weather-app/
│
├── app.py              # Flask setup, routes, and weather API call
├── .env                # API key (keep this secret)
├── .gitignore          # Tells Git not to upload .env and venv
├── requirements.txt    # Python packages to install
├── README.md           # How to set up and run the project
├── LEARNING_NOTES.md   # Beginner explanations of the code
│
├── templates/
│   └── index.html      # The web page (form and weather result)
│
└── static/
    └── style.css       # Simple page styling
```

## Basic explanation of Flask

Flask is a Python tool that turns this program into a small website.

- `@app.route("/")` means: when someone visits the home page, run the `home` function.
- `@app.route("/weather", methods=["POST"])` means: when someone submits the search form, run the `weather` function.
- `request.form.get("city")` reads the city that the user typed.
- `render_template("index.html", ...)` sends the HTML page back to the browser, including the weather data.

You do not need extra Flask features for this project.

## Basic explanation of the Weather API

An API is a way for one program to ask another program for data.

This app uses OpenWeatherMap's current weather endpoint:

```
https://api.openweathermap.org/data/2.5/weather
```

Python sends:

- `q`: the city name
- `appid`: your API key
- `units`: `metric` so temperature is in Celsius

The API replies with JSON. Python turns that JSON into a dictionary with `response.json()`, then reads values such as `data["main"]["temp"]`.

## Next reading

Open `LEARNING_NOTES.md` after you run the app. It explains the Python, Flask, HTML, API, and `.env` ideas used in this project.
