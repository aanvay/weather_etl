import requests
import pandas as pd
import sqlite3
from datetime import datetime

# Your API key
API_KEY = "a495df4f6477dfb354b05fff9bf28acf"

# 10 Indian cities
CITIES = [
    "Delhi", "Mumbai", "Bangalore", "Kolkata", "Chennai",
    "Hyderabad", "Pune", "Ahmedabad", "Jaipur", "Lucknow"
]


def extract_weather_data():
    """Fetch weather data from OpenWeather API"""
    weather_data = []

    for city in CITIES:
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city},IN&appid={API_KEY}"
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()
            weather_data.append({
                'city': city,
                'temperature_k': data['main']['temp'],
                'feels_like_k': data['main']['feels_like'],
                'humidity': data['main']['humidity'],
                'pressure': data['main']['pressure'],
                'weather': data['weather'][0]['description'],
                'wind_speed': data['wind']['speed'],
                'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            })
            print(f"✓ Fetched data for {city}")
        else:
            print(f"✗ Failed to fetch data for {city}")

    return weather_data

def transform_weather_data(weather_data):
    """Clean and transform the data"""
    df = pd.DataFrame(weather_data)

    # Convert Kelvin to Celsius
    df['temperature_c'] = (df['temperature_k'] - 273.15).round(2)
    df['feels_like_c'] = (df['feels_like_k'] - 273.15).round(2)

    # Drop Kelvin columns
    df = df.drop(['temperature_k', 'feels_like_k'], axis=1)

    # Handle any nulls (though API usually doesn't have nulls)
    df = df.fillna(0)

    print(f"\n✓ Transformed {len(df)} records")
    return df


def load_to_database(df):
    """Load data into SQLite database"""
    # Connect to database (creates if doesn't exist)
    conn = sqlite3.connect('weather_data.db')

    # Append data to table
    df.to_sql('weather', conn, if_exists='append', index=False)

    print(f"✓ Loaded {len(df)} records to database")

    conn.close()


def run_etl():
    """Main ETL pipeline"""
    print("=" * 50)
    print("WEATHER ETL PIPELINE - RUNNING")
    print("=" * 50)

    # Extract
    print("\n[1/3] EXTRACTING data from API...")
    raw_data = extract_weather_data()

    # Transform
    print("\n[2/3] TRANSFORMING data...")
    clean_data = transform_weather_data(raw_data)

    # Load
    print("\n[3/3] LOADING data to database...")
    load_to_database(clean_data)

    print("\n" + "=" * 50)
    print("ETL COMPLETE ✓")
    print("=" * 50)


if __name__ == "__main__":
    run_etl()