# Project Explanation and Architecture

## 1. What is a Weather Forecast & Alert Application?
A Weather Forecast & Alert Application is an automated software program that retrieves weather data for various geographic locations, parses it, checks for specific critical weather conditions (like extreme heat or high chances of rain), and issues alerts and reports.

### What problem does it solve?
In many industries, weather dictates daily operations. Unexpected rain or extreme temperatures can cause delays, damage, or safety hazards. This application automates the monitoring process, removing the need for manual weather checks and ensuring timely notifications.

### Why is it useful?
- **Users/Travelers:** Plan trips safely by avoiding thunderstorms or extreme heat.
- **Logistics Companies:** Reroute shipments if bad weather is detected on the primary route.
- **Farmers:** Know when it will rain to optimize crop watering schedules.
- **Event Planners:** Prepare backup indoor options if high chances of rain are forecast.

## 2. Technical Workflow
1. **User Configuration:** The user provides city names and alert thresholds via configuration files (`.env` or JSON).
2. **Data Fetching:** The `api_client` module sends a REST GET request to a Weather API (or reads local JSON for simulation).
3. **Data Parsing:** The `analyzer` module takes the raw, nested JSON response and flattens it into structured Pandas DataFrames.
4. **Alert Checking:** The `alert_system` module loops through the structured data and checks if conditions meet the defined thresholds.
5. **Output Generation:** The `report_generator` module writes the DataFrames to CSV files and compiles alerts into a text document.

## 3. Project Architecture Diagram

```
[ Input Configurations ] -> (.env, city list)
        |
        V
[ src/api_client.py ]    <- (GET request) -> [ External Weather API ]
        |
        +-- (JSON Response)
        |
        V
[ src/analyzer.py ]      -> Extracts: Current Weather & Forecast into Pandas DataFrames
        |
        V
[ src/alert_system.py ]  -> Evaluates Logic (if Temp > 35, if Humidity > 80, if Rain)
        |
        V
[ src/report_generator ] -> Outputs:
                            1. outputs/current_weather.csv
                            2. outputs/forecast_weather.csv
                            3. outputs/weather_alerts_report.txt
```

## 4. Virtual Simulation vs Live API
**Why use a Virtual Simulation?**
- As a student, paid APIs or strict rate limits can be a blocker.
- Simulation uses a mock JSON file (`data/sample_weather_data.json`) that perfectly mirrors the structure of a real API response.
- It proves that the logic (parsing, alerting, reporting) works flawlessly. You can simply plug an API key into the `api_client` later without changing the core application logic.
