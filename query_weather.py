import sqlite3
import pandas as pd 
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "weather.db"


def main():
    if not DB_PATH.exists():
        print("Database not found. Run create_database.py first.")
        return

    conn = sqlite3.connect(DB_PATH)

    try:
        queries = {
            "1": """
                SELECT city,
                       ROUND(AVG(high_temp_c), 2) AS average_high,
                       ROUND(AVG(low_temp_c), 2) AS average_low,
                       MAX(high_temp_c) AS highest_temperature,
                       MIN(low_temp_c) AS lowest_temperature
                FROM clean_weather
                GROUP BY city
            """,

            "2": """
                SELECT city,
                       ROUND(AVG(precipitation_chance), 2)
                       AS average_precipitation
                FROM clean_weather
                GROUP BY city
                ORDER BY average_precipitation DESC
            """,

            "3": """
                SELECT city,
                       ROUND(AVG(humidity), 2) AS average_humidity,
                       ROUND(AVG(wind_speed), 2) AS average_wind_speed
                FROM clean_weather
                GROUP BY city
            """,

            "4": """
                SELECT *
                FROM clean_weather
                ORDER BY city, date
            """
        }

        while True:
            print("\nWeather Analysis Menu")
            print("1. Temperature comparison")
            print("2. Precipitation comparison")
            print("3. Humidity and wind speed")
            print("4. View all weather records")
            print("5. Exit")

            choice = input("Select an option: ")

            if choice == "5":
                break

            if choice in queries:
                results = pd.read_sql_query(queries[choice], conn)
                print(results.to_string(index=False))
            else:
                print("Invalid option. Please try again.")

    finally:
        conn.close()


if __name__ == "__main__":
    main()