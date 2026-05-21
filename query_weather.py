import sqlite3
import pandas as pd

# Connect to database
conn = sqlite3.connect('weather_data.db')

print("=" * 60)
print("WEATHER DATA ANALYSIS")
print("=" * 60)

# Query 1: Current temperature of all cities
print("\n1. Current temperatures across cities:")
query1 = "SELECT city, temperature_c, humidity, weather FROM weather ORDER BY timestamp DESC LIMIT 10"
df1 = pd.read_sql_query(query1, conn)
print(df1.to_string(index=False))

# Query 2: Hottest city right now
print("\n2. Hottest city:")
query2 = "SELECT city, MAX(temperature_c) as temp FROM weather GROUP BY city ORDER BY temp DESC LIMIT 1"
df2 = pd.read_sql_query(query2, conn)
print(df2.to_string(index=False))

# Query 3: Average temperature by city
print("\n3. Average temperature by city:")
query3 = "SELECT city, ROUND(AVG(temperature_c), 2) as avg_temp FROM weather GROUP BY city ORDER BY avg_temp DESC"
df3 = pd.read_sql_query(query3, conn)
print(df3.to_string(index=False))

# Query 4: Total records in database
print("\n4. Total records:")
query4 = "SELECT COUNT(*) as total_records FROM weather"
df4 = pd.read_sql_query(query4, conn)
print(f"Total: {df4['total_records'][0]}")

conn.close()