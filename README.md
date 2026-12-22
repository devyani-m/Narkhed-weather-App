# Narkhed Weather App

A beginner-friendly Python CLI project that displays live weather information for Narkhed, Maharashtra, India using the OpenWeather API.

## Features
- Live temperature in Celsius
- Feels-like temperature
- Humidity, weather condition and wind speed
- Short forecast for the next three 3-hour time slots
- Error handling for invalid cities, API errors and internet problems
- API key stored in a `.env` file (not inside the Python source code)
- In-memory cache for 10 minutes

## Requirements
- Python 3.9 or newer
- Internet connection
- OpenWeather API key

## Setup

1. Download and extract the project.
2. Open a terminal in the project folder.
3. Install the required packages:

   ```bash
   pip install -r requirements.txt
   ```

4. Copy `.env.example` and rename the copy to `.env`.
5. Open `.env` and replace the sample text with your own API key:

   ```text
   OPENWEATHER_API_KEY=your_actual_api_key
   ```

6. Run the application:

   ```bash
   python weather_app.py
   ```

7. Press Enter when asked for a city to get Narkhed weather. You can also type another city name. Type `q` to quit.

## API key protection
The API key is stored in `.env` and loaded with `python-dotenv`. The `.env` file is listed in `.gitignore`, so it should not be uploaded to GitHub or shared with anyone. Only share `.env.example`, which contains a placeholder and no real key.

## APIs used
- OpenWeather Geocoding API: converts the city name into latitude and longitude.
- OpenWeather Current Weather API: provides current weather details.
- OpenWeather 5 Day / 3 Hour Forecast API: provides forecast data.

## Example output
The values below are only an example of the display format, not live weather readings.

```text
WELCOME TO NARKHED WEATHER APP

LIVE WEATHER - NARKHED
Temperature : 27.0 °C
Feels like  : 28.0 °C
Humidity    : 55%
Condition   : Clear Sky
Wind speed  : 2.5 m/s

SHORT FORECAST (next 3 time slots)
2026-12-20 18:00:00 | 26.5 °C | Clear Sky
2026-12-20 21:00:00 | 24.0 °C | Few Clouds
2026-12-21 00:00:00 | 22.5 °C | Clear Sky
```

**Note:** You must add your own valid API key in `.env` before running the app. The project does not include an API key.
