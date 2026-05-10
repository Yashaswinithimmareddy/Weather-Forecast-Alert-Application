# Weather Forecast & Alert Application ⛅⛈️

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![Pandas](https://img.shields.io/badge/Pandas-Data_Analysis-green.svg)
![Requests](https://img.shields.io/badge/Requests-API_Integration-yellow.svg)

A professional Python-based automation project that fetches weather data, analyzes current conditions and forecasts, and generates intelligent alerts for bad weather, high temperature, and high humidity. It includes report generation and a simulation mode for easy testing.

This project demonstrates strong skills in **API Integration**, **Data Parsing (JSON)**, **Pandas Dataframes**, and **Automation**.

## 📌 Features
- **API Integration / Simulation Mode:** Switch seamlessly between fetching live data from OpenWeatherMap/WeatherAPI or using local JSON sample data.
- **Data Parsing:** Converts raw nested JSON responses into clean Pandas DataFrames.
- **Automated Alerts:** Evaluates weather metrics against customizable thresholds (e.g., Temp > 35°C, Rain Chance > 50%) to generate alerts.
- **Report Generation:** Automatically exports analyzed data to CSV and generates a summary text report.

## 📁 Folder Structure
```
Weather-Forecast-Alert-Application/
│
├── data/
│   └── sample_weather_data.json   # Simulation data
├── src/
│   ├── api_client.py              # Fetches data from API/JSON
│   ├── analyzer.py                # Parses JSON into Pandas DataFrames
│   ├── alert_system.py            # Checks conditions for alerts
│   └── report_generator.py        # Exports CSVs and text reports
├── outputs/                       # Generated files will appear here
├── docs/                          # Interview prep and explanations
├── .env.example                   # Template for environment variables
├── .gitignore                     # Ignored files for GitHub
├── requirements.txt               # Required Python packages
└── main.py                        # Main entry point for the application
```

## 🛠️ Tech Stack
- **Language:** Python
- **Libraries:** Requests, Pandas, python-dotenv, JSON (built-in)
- **Data Formats:** JSON, CSV

## 🚀 Setup & Installation Guide

1. **Clone the Repository**
   ```bash
   git clone https://github.com/yourusername/Weather-Forecast-Alert-Application.git
   cd Weather-Forecast-Alert-Application
   ```

2. **Create a Virtual Environment (Optional but recommended)**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate
   # Mac/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Setup**
   - Rename `.env.example` to `.env`
   - Add your API Key if you want to use the Live API (otherwise, simulation mode works out-of-the-box).
   - Set custom alert thresholds in `.env`.

## 💻 How to Run the Project

By default, `main.py` is set to run in **Simulation Mode** using local JSON data. This ensures it works without an API key.

Run the main script:
```bash
python main.py
```

**Expected Output:**
- The console will display the current weather, forecast, and generated alerts.
- New files (`current_weather.csv`, `forecast_weather.csv`, `weather_alerts_report.txt`) will be generated in the `outputs/` folder.

To run with a live API, change `use_simulation=True` to `use_simulation=False` in `main.py` and ensure your `OPENWEATHER_API_KEY` is configured in `.env`.

## 💡 Learning Outcomes
- Handling REST API responses using `requests`
- Data manipulation with `pandas`
- Implementing modular code architecture (`src/` structure)
- Automating report generation and basic alerting logic
- Using environment variables for secure credential storage

## 📜 License
This project is for educational and portfolio building purposes.
