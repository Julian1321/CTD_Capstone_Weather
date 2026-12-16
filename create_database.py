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

    finally:
        conn.close()

if __name__ == "__main__":
    create_database()