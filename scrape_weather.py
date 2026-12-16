from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd

cities = {
    "Manchester": "https://www.timeanddate.com/weather/uk/manchester/ext",
    "Chicago": "https://www.timeanddate.com/weather/usa/chicago/ext",
    "Hamilton": "https://www.timeanddate.com/weather/@z-us-13346/ext"
}
def scrape_weather():
    driver = webdriver.Chrome()
    weather_data = []

    try:
        for city, url in cities.items():
            print(f"Collecting weather data for {city}")

            driver.get(url)

            table = WebDriverWait(driver, 20).until(
                EC.presence_of_element_located((
                    By.XPATH,
                    "//table[.//th[normalize-space()='Temperature']]"
                ))
            )

            rows = table.find_elements(
                By.CSS_SELECTOR, "tbody tr"
            )

            for row in rows:
                cells = row.find_elements(
                    By.XPATH, "./th | ./td"
                )

                if len(cells) != 13:
                    continue

                weather_data.append({
                    "city": city,
                    "date": cells[0].text,
                    "temperature": cells[2].text,
                    "condition": cells[3].text,
                    "feels_like": cells[4].text,
                    "wind_speed": cells[5].text,
                    "humidity": cells[7].text,
                    "precipitation_chance": cells[8].text,
                    "sunrise": cells[11].text,
                    "sunset": cells[12].text
                })
    finally:
        driver.quit()

    return pd.DataFrame(weather_data)
def clean_weather(snapshot_date):
    df = pd.read_csv("weather_raw.csv")

    print("\nBefore cleaning:")
    print(df.head())
    print("Original shape:", df.shape)
    print("Missing values:\n", df.isna().sum())
    print("Duplicate rows:", df.duplicated().sum())

    df = df.drop_duplicates().copy()

    for column in df.select_dtypes(include=["object", "string"]):
        df[column] = df[column].str.strip()

    reference = pd.Timestamp(snapshot_date)

    date_text = df["date"].str.extract(
    r"(\d{1,2}\s+[A-Za-z]{3})", expand=False
    )

    df["date"] = pd.to_datetime(
        date_text + f" {reference.year}",
        format="%d %b %Y",
        errors="coerce"
    )

    rollover = df["date"] < reference - pd.Timedelta(days=1)
    df.loc[rollover, "date"] += pd.DateOffset(years=1)

    # Standardize negative signs
    df["temperature"] = df["temperature"].str.replace("−", "-")
    df["feels_like"] = df["feels_like"].str.replace("−", "-")

    # Separate high and low temperatures in Celsius
    temperatures = df["temperature"].str.extract(
        r"(-?\d+)\s*/\s*(-?\d+)\s*°\s*C"
    )

    df["high_temp_c"] = pd.to_numeric(
        temperatures[0], errors="coerce"
    )

    df["low_temp_c"] = pd.to_numeric(
        temperatures[1], errors="coerce"
    )

    patterns = {
        "feels_like": r"(-?\d+)\s*°\s*C",
        "wind_speed": r"(\d+)\s*mph",
        "humidity": r"(\d+)\s*%",
        "precipitation_chance": r"(\d+)\s*%"
    }

    for column, pattern in patterns.items():
        df[column] = pd.to_numeric(
            df[column].str.extract(pattern, expand=False),
            errors="coerce"
        )

    # Remove records missing essential information
    df = df.dropna(
        subset=["city", "date", "high_temp_c", "low_temp_c"]
    )

    df = df.drop_duplicates(subset=["city", "date"])

    # Calculate additional temperature features
    df["average_temp_c"] = (
        df["high_temp_c"] + df["low_temp_c"]
    ) / 2

    df["temperature_range"] = (
        df["high_temp_c"] - df["low_temp_c"]
    )

    df = df.drop(columns=["temperature"])

    print("\nAfter cleaning:")
    print(df.head())
    print("Cleaned shape:", df.shape)
    print("Missing values:\n", df.isna().sum())

    df.to_csv("weather_clean.csv", index=False)

    print("\nCleaned weather data saved successfully.")

def main():
    df = scrape_weather()

    if df.empty:
        print("No weather data found.")
        return

    print("\nRaw Weather Data:")
    print(df.head())

    print("\nDataset shape:", df.shape)
    print(df["city"].value_counts())

    df.to_csv("weather_raw.csv", index=False)

    print("\nRaw weather data saved successfully.")

    clean_weather(pd.Timestamp.today().date())


if __name__ == "__main__":
    main()
