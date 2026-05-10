import os
from dotenv import load_dotenv

from src.api_client import WeatherAPIClient
from src.analyzer import WeatherAnalyzer
from src.alert_system import AlertSystem
from src.report_generator import ReportGenerator

def main():
    # Load environment variables (API keys, thresholds)
    load_dotenv()
    
    print("="*50)
    print("   WEATHER FORECAST & ALERT APPLICATION")
    print("="*50)

    # Step 1: Initialize API Client & Fetch Data
    # To run with real API, set use_simulation=False and provide key in .env
    client = WeatherAPIClient(use_simulation=True)
    weather_data = client.get_weather_data()
    
    if not weather_data:
        print("[ERROR] No weather data retrieved. Exiting application.")
        return

    # Step 2: Parse and Analyze Data
    analyzer = WeatherAnalyzer(weather_data)
    current_df = analyzer.extract_current_weather()
    forecast_df = analyzer.extract_forecast()
    
    print("\n--- Current Weather Data ---")
    print(current_df.to_string())
    
    print("\n--- Forecast Data ---")
    print(forecast_df.to_string())

    # Step 3: Check Alert Conditions
    # We can fetch thresholds from .env, or use defaults
    temp_thresh = float(os.getenv("TEMP_THRESHOLD_C", 35.0))
    humidity_thresh = float(os.getenv("HUMIDITY_THRESHOLD", 80.0))
    
    alert_system = AlertSystem(temp_threshold=temp_thresh, humidity_threshold=humidity_thresh)
    
    current_alerts = alert_system.generate_current_weather_alerts(current_df)
    forecast_alerts = alert_system.generate_forecast_alerts(forecast_df)
    
    print("\n--- Generated Alerts ---")
    if not current_alerts and not forecast_alerts:
        print("No alerts! Weather is normal.")
    else:
        for alert in current_alerts + forecast_alerts:
            print(alert)

    # Step 4: Generate Output Reports
    report_gen = ReportGenerator(output_dir="outputs")
    report_gen.save_dataframes_to_csv(current_df, forecast_df)
    report_gen.generate_alert_report(current_alerts, forecast_alerts)
    
    print("\n[SUCCESS] Application execution completed. Check 'outputs' folder for reports.")
    print("="*50)

if __name__ == "__main__":
    main()
