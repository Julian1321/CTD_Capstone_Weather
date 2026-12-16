Overview:
My project compares weather forecasts in Manchester, England, Chicago, Illinois, and Hamilton, New York.

The goal is to explore difference in temperature, weather conditions, humidity, wind speed, and precipitation across the 3 locations.

Data source:
https://www.timeanddate.com/weather/

Research Questions:
- Which city has the highest and lowest temperatures?
- How do temperatures vary over the forecast period?
- Which city has the highest chance of precipitation?
- How do humidity and wind speed differ across cities?

Tool and Libraries:
- Python
- Selenium
- Pandas
- SQLite

Data Cleaning:
The original dataset contained 45 rows and 10 columns

I checked for missing values, removed duplicates, standardized datesm converted weather measurements into numerical values, and separated hugh and low temperature range. 

I also created average temperature and temperature range.

The cleaned dataset contains 45 rows and 13 columns with no missing values.

Project files:
- scrape_weather.py: Web scraping and data cleaning
- weather_raw.csv: Original weather forecast data
- weather_raw.csv: Cleaned weather forecast data
- requirments.txt: Python dependencies.

Limitations:
The data represents weather forecasts and not actual historicial weather observations.

Future Development:
- Store cleaned data in a SQLite database.
- Analyze weather data using SQL queries.
- Create an interactive dashboard using Streamlit.

SQLite Database:
I used SQLite to store the raw and cleaned weather data in two separate tables.

raw_weather - Contains the original weather forecast data
clean_weather - Contains the cleaned and transformed data

Database Validation and SQL Analysis:
I validated the cleaned dataset by checking for missing values, duplicate records, duplicate city and date combinations, and invalid temperature ranges.

All validation checks passed successfully.

Both SQLite tables contain 45 records, with 15 weather forecast records for each city.

I used SQL aggregation functions to compare weather forecasts of three places.

## Dashboard
I created an interactive dashboard using Streamlit and Plotly to compare weather forecasts in Manchester, Chicago, and Hamilton, New York.

The dashboard includes four visualizations:

- Daily temperature trends
- Average high and low temperatures
- Daily chance of precipitation
- Humidity and wind speed

Users can filter the data by city and date range.

Command-Line SQL Analysis:

I created query_weather.py to allow users to explore
weather data through SQL queries without opening
the dashboard.

## Findings
- Manchester had the warmest average forecast temperatures.
- Manchester had the highest average humidity and chance of precipitation.
- Chicago had the highest average wind speed.
- Hamilton had the highest and lowest individual forecast temperatures.

These findings are based on the December 15-29, 2026 forecast data.

## How to Run the Project

Install the required libraries:

```bash
pip install -r requirements.txt
```

Collect weather data using Selenium:

```bash
python scrape_weather.py
```

Create the SQLite database:

```bash
python create_database.py
```

Run the SQL analysis:

```bash
python query_weather.py
```

Launch the interactive dashboard:

```bash
python -m streamlit run streamlit_app.py
```

## Dashboard Screenshot:
![Weather Dashboard](dashboard.png)