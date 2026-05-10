class AlertSystem:
    def __init__(self, temp_threshold=35.0, humidity_threshold=80.0, rain_chance_threshold=50.0):
        """
        Initializes the Alert System with thresholds.
        """
        self.temp_threshold = temp_threshold
        self.humidity_threshold = humidity_threshold
        self.rain_chance_threshold = rain_chance_threshold

    def generate_current_weather_alerts(self, current_df):
        """
        Checks current weather DataFrame against thresholds and returns alert messages.
        """
        alerts = []
        if current_df.empty:
            return alerts
            
        for index, row in current_df.iterrows():
            city = row['City']
            temp = row['Temperature (C)']
            humidity = row['Humidity (%)']
            condition = row['Condition']

            if temp >= self.temp_threshold:
                alerts.append(f"[ALERT] {city}: High Temperature Alert! Current temp is {temp}°C.")
                
            if humidity >= self.humidity_threshold:
                alerts.append(f"[ALERT] {city}: High Humidity Alert! Current humidity is {humidity}%.")
                
            if "Rain" in condition or "Storm" in condition:
                alerts.append(f"[ALERT] {city}: Bad Weather Alert! Current condition is '{condition}'.")

        return alerts

    def generate_forecast_alerts(self, forecast_df):
        """
        Checks forecast DataFrame for potential future issues (like high rain chance).
        """
        alerts = []
        if forecast_df.empty:
            return alerts
            
        for index, row in forecast_df.iterrows():
            city = row['City']
            date = row['Date']
            rain_chance = row['Rain Chance (%)']
            max_temp = row['Max Temp (C)']
            
            if rain_chance >= self.rain_chance_threshold:
                alerts.append(f"[FORECAST WARNING] {city} on {date}: High chance of rain ({rain_chance}%).")
                
            if max_temp >= self.temp_threshold:
                alerts.append(f"[FORECAST WARNING] {city} on {date}: High max temperature expected ({max_temp}°C).")

        return alerts
