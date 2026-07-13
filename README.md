# weather-info-1.0

A simple Python weather application built with **Tkinter** for the interface and **Requests** for fetching live weather data.

## Features

- Simple and user-friendly GUI
- Search weather by city name
- Shows:
  - Temperature
  - Feels like
  - Humidity
  - Wind speed
  - Weather condition
- Error handling for invalid city names or API issues

## Requirements

Before running the project, make sure you have:

- Python 3 installed
- `requests` library installed
- An OpenWeather API key

## Installation

1. Clone the repository:

```bash
git clone https://github.com/your-username/weather-app.git
cd weather-app
```

2. Install dependencies:

```bash
pip install requests
```

3. Open the Python file and replace:

```python
API_KEY = "YOUR_API_KEY"
```

with your real OpenWeather API key.

## Usage

Run the app with:

```bash
python weather_app.py
```

Then:

1. Enter a city name
2. Click **Get Weather**
3. View the current weather details

## Example

If you enter `Bengaluru`, the app will display the current weather information for Bengaluru if the API key is valid and active.

## Project Structure

```bash
weather-app/
│── weather_app.py
│── README.md
```

## Common Errors

### Invalid API key
- Make sure the API key is correct
- New OpenWeather keys may take some time to activate

### Module not found: requests
Install requests with:

```bash
python -m pip install requests
```

## Technologies Used

- Python
- Tkinter
- Requests
- OpenWeather API
