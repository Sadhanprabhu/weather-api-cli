# Real-Time Weather CLI (SOSC Challenge 2)

A terminal-based Python application that fetches and displays live weather data from two external REST APIs:
1. **Main Task:** Open-Meteo (public API, no API key required)
2. **Bonus Task:** OpenWeather (API key stored securely in `.env`)

## APIs & Endpoints Used

* **Open-Meteo** (no API key)
  * Endpoint: `https://api.open-meteo.com/v1/forecast`
  * Example request: `https://api.open-meteo.com/v1/forecast?latitude=12.9141&longitude=74.8560&current=temperature_2m,relative_humidity_2m,wind_speed_10m&timezone=auto`
* **OpenWeather** (bonus — requires API key)
  * Endpoint: `https://api.openweathermap.org/data/2.5/weather`
  * Query parameters passed via `requests`: `q` (city), `appid` (key read from `.env`), `units=metric`

## Files in This Project

* `main.py` — Contains the API integration code (`fetch_open_meteo` and `fetch_openweather`) and the terminal menu.
* `.env` — Local file (ignored by Git) storing `OPENWEATHER_API_KEY` for the bonus track.
* `.env.example` — Placeholder template showing the required variable name.
* `.gitignore` — Keeps `.env`, `.venv/`, `__pycache__/`, and `.DS_Store` out of Git.
* `requirements.txt` — Python packages used (`requests`, `python-dotenv`).

## How to Run

1. Clone this repository and open the project folder:
   ```bash
   git clone https://github.com/Sadhanprabhu/weather-api-cli.git
   cd weather-api-cli
   ```
2. Create and activate a virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```
   *(On Windows: `.venv\Scripts\activate`)*
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. For the bonus track (OpenWeather), copy `.env.example` to `.env` and add your own API key:
   ```bash
   cp .env.example .env
   ```
5. Run the program:
   ```bash
   python3 main.py
   ```