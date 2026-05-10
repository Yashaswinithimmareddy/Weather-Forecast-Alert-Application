import os

class ReportGenerator:
    def __init__(self, output_dir="outputs"):
        """
        Initializes ReportGenerator. Ensures the output directory exists.
        """
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)

    def save_dataframes_to_csv(self, current_df, forecast_df):
        """
        Saves the Pandas DataFrames to CSV files.
        """
        if not current_df.empty:
            current_path = os.path.join(self.output_dir, "current_weather.csv")
            current_df.to_csv(current_path, index=False)
            print(f"[INFO] Saved current weather data to {current_path}")
            
        if not forecast_df.empty:
            forecast_path = os.path.join(self.output_dir, "forecast_weather.csv")
            forecast_df.to_csv(forecast_path, index=False)
            print(f"[INFO] Saved forecast weather data to {forecast_path}")

    def generate_alert_report(self, current_alerts, forecast_alerts):
        """
        Saves all generated alerts into a text report file.
        """
        report_path = os.path.join(self.output_dir, "weather_alerts_report.txt")
        
        with open(report_path, 'w') as file:
            file.write("=== WEATHER FORECAST & ALERT REPORT ===\n\n")
            
            file.write("--- CURRENT WEATHER ALERTS ---\n")
            if current_alerts:
                for alert in current_alerts:
                    file.write(f"{alert}\n")
            else:
                file.write("No current alerts.\n")
                
            file.write("\n--- FORECAST WARNINGS ---\n")
            if forecast_alerts:
                for alert in forecast_alerts:
                    file.write(f"{alert}\n")
            else:
                file.write("No forecast warnings.\n")

        print(f"[INFO] Generated complete alert report at {report_path}")
