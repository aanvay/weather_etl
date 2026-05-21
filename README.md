# Weather ETL Pipeline

Automated data pipeline that extracts weather data from OpenWeather API, transforms it, and loads into SQLite database with daily scheduling.

## 🔄 Pipeline Flow

**Extract** → Fetch live weather data for 10 Indian cities via OpenWeather API  
**Transform** → Convert Kelvin to Celsius, clean nulls, add timestamps  
**Load** → Insert into SQLite database for analysis

## 🛠️ Tech Stack

- **Python 3.14**
- **Requests** — API calls
- **Pandas** — data transformation
- **SQLite** — database storage
- **Windows Task Scheduler** — automation

## 📊 Features

- Tracks temperature, humidity, pressure, wind speed for 10 cities
- Automated daily execution
- SQL queries for trend analysis (hottest city, averages, etc.)
- Incremental data loading (appends new records daily)

## 🚀 How to Run

```bash
# One-time setup
pip install requests pandas

# Run ETL manually
python weather_etl.py

# Query the data
python query_weather.py
```

## 📁 Files

- `weather_etl.py` — Main ETL script
- `query_weather.py` — SQL analysis queries
- `weather_data.db` — SQLite database (created after first run)

## 🔑 API Key

Get free API key from [OpenWeatherMap](https://openweathermap.org/api)