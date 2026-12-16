import sqlite3
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

RAW_CSV = BASE_DIR / "weather_raw.csv"
CLEAN_CSV = BASE_DIR / "weather_clean.csv"
DB_PATH = BASE_DIR / "weather.db"


def create_database():

    raw_df = pd.read_csv(RAW_CSV)
    clean_df = pd.read_csv(CLEAN_CSV)

    print("Raw dataset shape:", raw_df.shape)
    print("Cleaned dataset shape:", clean_df.shape)

    print("\nData Validation:")
    print("Missing values:", clean_df.isna().sum().sum())
    print("Duplicate rows:", clean_df.duplicated().sum())

    print("Duplicate city and date records:",
          clean_df.duplicated(subset=["city", "date"]).sum())

    print("Invalid temperature ranges:",
          (clean_df["high_temp_c"] < clean_df["low_temp_c"]).sum())

    print("\nRecords per city:")
    print(clean_df["city"].value_counts())

    conn = sqlite3.connect(DB_PATH)

    try:
        raw_df.to_sql(
            "raw_weather",
            conn,
            if_exists="replace",
            index=False
        )

        clean_df.to_sql(
            "clean_weather",
            conn,
            if_exists="replace",
            index=False
        )

        print("\nDatabase created successfully.")

        tables = pd.read_sql_query(
            "SELECT name FROM sqlite_master WHERE type='table'", 
            conn
        )

        print("\nDatabase tables:")
        print(tables)

        for table in ["raw_weather", "clean_weather"]:
            count = pd.read_sql_query(
                f"SELECT COUNT(*) AS total FROM {table}",
                conn
            )

            print(f"\nRecords in {table}:")
            print(count)

        print("\nCleaned weather data:")
        print(pd.read_sql_query(
            "SELECT * FROM clean_weather LIMIT 5",
            conn
        ))
        query = """
        SELECT
            city,
            COUNT(*) AS total_records,
                ROUND(AVG(high_temp_c), 2) AS avg_high,
                ROUND(AVG(low_temp_c), 2) AS avg_low,
                MAX(high_temp_c) AS highest_temp,
                MIN(low_temp_c) AS lowest_temp,
                ROUND(AVG(humidity), 2) AS avg_humidity,
                ROUND(AVG(wind_speed), 2) AS avg_wind_speed
            FROM clean_weather
            GROUP BY city
         """

        print("\nWeather Summary by City:")
        print(pd.read_sql_query(query, conn).to_string(index=False))
    
    finally:
        conn.close()

if __name__ == "__main__":
    create_database()