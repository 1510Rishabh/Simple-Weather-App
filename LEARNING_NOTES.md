# Learning Notes

These notes explain the **actual code** in this weather app. Read them as if we are sitting together and walking through the files.

The main files to look at are:

- `app.py`
- `templates/index.html`
- `.env`

---

## Python

### Imports

At the top of `app.py` you will see:

```python
import os
import requests
from flask import Flask, render_template, request
from dotenv import load_dotenv
```

An **import** brings in extra tools that Python does not include by default.

- `os` lets us read environment variables, such as the API key.
- `requests` lets us ask a website (the weather API) for data.
- `Flask`, `render_template`, and `request` come from Flask.
- `load_dotenv` comes from `python-dotenv` and reads the `.env` file.

### Variables

A variable stores a value so we can use it later.

```python
city_name = data["name"]
temperature = main_info["temp"]
```

`city_name` is a string (text). `temperature` is a number (float).

### Functions

A function is a named group of steps.

```python
def get_weather_for_city(city):
```

This function's job is: take a city name, ask the weather API, and return the result.

### Parameters

A parameter is an input that a function receives.

In `get_weather_for_city(city)`, `city` is the parameter. When we call:

```python
weather_info, error_message = get_weather_for_city(city)
```

we pass in the city the user typed.

### Return

`return` sends values back to the code that called the function.

This function returns **two** values:

```python
return weather_info, None
```

or, if something went wrong:

```python
return None, "City not found. Please check the spelling and try again."
```

- First value: weather data (or `None`)
- Second value: an error message (or `None`)

`None` means "there is nothing here."

### Dictionaries

A dictionary stores data with names (keys) and values.

The weather API sends JSON that looks like a nested dictionary:

```python
{
    "name": "London",
    "sys": {
        "country": "GB"
    },
    "main": {
        "temp": 18.5,
        "humidity": 70
    }
}
```

In Python:

- `data["name"]` is `"London"`
- `data["main"]` is the inner dictionary `{"temp": 18.5, "humidity": 70}`
- `data["main"]["temp"]` is `18.5`

In `app.py` this is written in small steps so it is easier to follow:

```python
main_info = data["main"]
temperature = main_info["temp"]
humidity = main_info["humidity"]
```

That is the same idea as `data["main"]["temp"]`, just broken into two lines.

### Lists

A list is an ordered collection.

OpenWeatherMap puts weather conditions in a list called `"weather"`:

```python
"weather": [
    {
        "description": "clear sky"
    }
]
```

In `app.py`:

```python
weather_list = data["weather"]
first_weather_item = weather_list[0]
weather_condition = first_weather_item["description"]
```

`weather_list[0]` means "the first item in the list." In Python, counting starts at 0.

### if / else

`if` lets the program choose what to do.

```python
if not city:
    return render_template("index.html", weather=None, error="Please enter a city name.")
```

If the user left the box empty (or only typed spaces), we show an error and we do **not** call the API.

We also check status codes:

```python
if response.status_code == 404:
    return None, "City not found. Please check the spelling and try again."
```

### try / except

Sometimes the internet fails. `requests.get()` can crash the program if there is no connection.

```python
try:
    response = requests.get(url, params=request_parameters, timeout=10)
except requests.exceptions.RequestException:
    return None, "Could not connect to the weather service. ..."
```

- Code inside `try` is what we hope will work.
- Code inside `except` runs only if that request fails.

`requests.exceptions.RequestException` is a specific error type that covers connection problems. It is still simple: "if the request itself failed, show this message."

---

## Flask

### What Flask is

Flask is a Python tool that allows our Python program to communicate with a web browser.

Without Flask, `app.py` would only run in the terminal. With Flask, you can open a web page, type a city, and click a button.

### Why we use Flask

We need Flask because:

1. The browser needs a web page (`index.html`).
2. The search form needs somewhere to send the city name.
3. Python needs a way to send the weather result back to the page.

Flask connects those three things.

### What `app = Flask(__name__)` means

```python
app = Flask(__name__)
```

This creates the Flask application.

Think of `app` as the manager of our tiny website. `__name__` tells Flask the name of this file so it knows where to find folders such as `templates` and `static`.

You do not need to understand `__name__` deeply yet. For now, remember: this line starts Flask.

### What a route is

A **route** is a URL path that Flask watches for.

- `/` is the home page: `http://127.0.0.1:5000/`
- `/weather` is the search path: `http://127.0.0.1:5000/weather`

When the browser visits a route, Flask runs the matching function.

### What `@app.route()` means

```python
@app.route("/")
def home():
    return render_template("index.html", weather=None, error=None)
```

The line with `@app.route` is connected to the function directly below it.

It means: "When someone visits `/`, run `home()`."

The second route is:

```python
@app.route("/weather", methods=["POST"])
def weather():
```

`methods=["POST"]` means this route is for form submissions.

- **GET** is used when you open a page.
- **POST** is used when a form sends data.

The home page uses GET (the default). The search route uses POST.

### What `request` does

`request` is Flask's way of reading what the browser sent.

```python
city = request.form.get("city")
```

This reads the value from the HTML input whose `name` is `"city"`.

### What `render_template()` does

```python
return render_template("index.html", weather=weather_info, error=error_message)
```

This function:

1. Finds `templates/index.html`
2. Puts Python values into the HTML
3. Sends the finished page to the browser

`weather=weather_info` means: in the HTML file, the name `weather` will hold the weather dictionary.

### How Flask receives form data

1. The HTML form has `action="/weather"` and `method="post"`.
2. The input has `name="city"`.
3. The user clicks Search.
4. The browser sends the city to Flask.
5. Flask runs the `weather()` function.
6. `request.form.get("city")` reads the city.

### How Flask sends data to HTML

Flask passes extra values into `render_template()`:

- `weather`
- `error`

In HTML, those values can be shown like this:

```html
{{ weather.city }}
{{ error }}
```

The `{{ }}` marks are Jinja, Flask's simple template language. They mean "insert this Python value here."

---

## HTML

### What HTML does

HTML describes the structure of a web page: headings, text, forms, and buttons.

The browser reads `index.html` and draws the page.

### What a form is

```html
<form action="/weather" method="post">
```

A **form** collects user input and sends it somewhere.

- `action="/weather"` tells the browser to send the data to the Flask `/weather` route.
- `method="post"` tells the browser to send it as a POST request.

### What input is

```html
<input type="text" name="city" placeholder="Enter a city, for example London" required>
```

This is the text box where the user types the city.

### What the `name` attribute does

`name="city"` is the label Flask uses to find the value.

If we wrote `name="place"` instead, then Flask would need:

```python
request.form.get("place")
```

The names must match.

### What the button does

```html
<button type="submit">Search</button>
```

`type="submit"` means: when clicked, send the form.

### How the form sends information to Flask

1. User types `Paris`.
2. User clicks Search.
3. Browser sends a POST request to `/weather`.
4. The request includes `city=Paris`.
5. Flask reads it with `request.form.get("city")`.

### Showing results in HTML

```html
{% if weather %}
    <h2>{{ weather.city }}, {{ weather.country }}</h2>
{% endif %}
```

- `{% if weather %}` means "only show this part if weather data exists."
- `{{ weather.city }}` prints the city from the dictionary Flask sent.

On the first visit, `weather` is `None`, so this block is hidden.

---

## API

### What an API is

An **API** (Application Programming Interface) is a way for one program to request data from another program.

Here, our Python app asks OpenWeatherMap: "What is the weather in this city?"

### What an endpoint is

An **endpoint** is a specific web address that does one job.

Our endpoint is:

```
https://api.openweathermap.org/data/2.5/weather
```

That address is for current weather.

### What an API key is

An **API key** is a secret password for using the API.

OpenWeatherMap gives you a key so it knows who is making the request. We store it in `.env`, not in `app.py`.

### What HTTP is

**HTTP** is the set of rules that browsers and servers use to send messages on the web.

When Python calls the weather API, it sends an HTTP request and gets an HTTP response.

### What GET means

**GET** means "please give me information."

We are not changing data on OpenWeatherMap. We are only asking for weather, so GET is the right choice.

(The HTML form uses POST because it is sending the user's city to *our* Flask app. Those are two different requests.)

### What `requests.get()` does

```python
response = requests.get(url, params=request_parameters, timeout=10)
```

This line:

1. Builds the full URL, including city, API key, and units
2. Sends a GET request to OpenWeatherMap
3. Waits for an answer (up to 10 seconds)
4. Stores the answer in `response`

`params=request_parameters` adds these extra pieces to the URL:

- `q` = city
- `appid` = API key
- `units` = metric

So a search for London becomes something like:

```
https://api.openweathermap.org/data/2.5/weather?q=London&appid=YOUR_KEY&units=metric
```

### What a response is

A **response** is the answer from the API.

It includes:

- a status code (did it work?)
- body data (the weather JSON)

### What status codes mean

A **status code** is a number that describes the result.

In this project we check:

| Code | Meaning in this app |
|------|---------------------|
| 200 | Success. Weather data is available. |
| 401 | The API key is missing or wrong. |
| 404 | The city name was not found. |
| other | Some other problem happened. |

### What JSON is

**JSON** is a text format for structured data. It looks similar to a Python dictionary.

Example:

```json
{
    "main": {
        "temp": 30,
        "humidity": 70
    }
}
```

### What `response.json()` does

```python
data = response.json()
```

The API sends JSON as text. `response.json()` converts that text into a Python dictionary named `data`.

After this line, we can use Python lookups:

- `data["main"]["temp"]` for temperature
- `data["main"]["humidity"]` for humidity
- `data["name"]` for the city
- `data["sys"]["country"]` for the country
- `data["weather"][0]["description"]` for the condition
- `data["wind"]["speed"]` for wind speed

That is how API JSON becomes Python data.

---

## Environment Variables

### What `.env` is

`.env` is a text file that stores secret settings.

In this project it contains:

```
WEATHER_API_KEY=your_api_key_here
```

### Why API keys shouldn't be hard-coded

Hard-coding would look like this:

```python
api_key = "abc123"
```

That is a bad idea because:

- anyone who sees `app.py` would see your key
- if you share the project, you might share the key by accident

Keeping the key in `.env` separates secrets from code.

### What `python-dotenv` does

```python
load_dotenv()
api_key = os.getenv("WEATHER_API_KEY")
```

1. `load_dotenv()` reads the `.env` file.
2. `os.getenv("WEATHER_API_KEY")` gets the key value.

Now `app.py` can use the key without containing the key.

### Why `.env` is in `.gitignore`

`.gitignore` tells Git which files not to save in version history.

`.env` is listed there so your API key is not uploaded if you later use GitHub.

The `venv` folder is also ignored because it is large and can be rebuilt with `pip install -r requirements.txt`.

---

## Application Flow

Here is the whole path, in simple words.

1. **User enters a city.**  
   The user types in the text box on `index.html`.

2. **HTML form sends the city to Flask.**  
   Clicking Search submits the form to `/weather` using POST.

3. **Flask receives the city.**  
   The `weather()` route runs and reads `request.form.get("city")`.

4. **Python creates the API request.**  
   `get_weather_for_city(city)` builds the URL details and calls `requests.get(...)`.

5. **Weather API responds.**  
   OpenWeatherMap sends back a status code and JSON.

6. **Python reads JSON.**  
   `data = response.json()` turns the JSON into a dictionary.

7. **Python extracts weather information.**  
   The function copies city, country, temperature, condition, humidity, and wind speed into `weather_info`.

8. **Flask sends information to HTML.**  
   `render_template("index.html", weather=weather_info, error=error_message)` passes the data to the page.

9. **HTML displays the result.**  
   `{{ weather.city }}` and the other `{{ }}` values appear on the page.

If something goes wrong (empty city, bad city name, bad API key, or no internet), Flask sends an `error` message instead, and the HTML shows it in red.

---

## Suggested study order

1. Run the app and search for a real city.
2. Read `templates/index.html` and match `name="city"` with `request.form.get("city")`.
3. Read the `home()` and `weather()` routes in `app.py`.
4. Read `get_weather_for_city()` slowly, especially `requests.get()` and `response.json()`.
5. Compare the JSON comments in `app.py` with the dictionary lookups.
6. Come back to this file whenever a line is unclear.
