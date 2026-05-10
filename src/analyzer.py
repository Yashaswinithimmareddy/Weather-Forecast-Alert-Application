import pandas as pd

class WeatherAnalyzer:
    def __init__(self, raw_data):
        """
        Initializes the analyzer with raw data fetched from the API/Simulator.
        """
        self.raw_data = raw_data

    def extract_current_weather(self):
        """
        Extracts current weather and formats it into a Pandas DataFrame.
        """
        if not self.raw_data:
            return pd.DataFrame()
        
        current_weather_list = []
        for city_data in self.raw_data:
            city_name = city_data.get('name')
            current = city_data.get('current', {})
            
            current_weather_list.append({
                "City": city_name,
                "Temperature (C)": current.get('temp_c'),
                "Humidity (%)": current.get('humidity'),
                "Condition": current.get('condition'),
                "Wind Speed (km/h)": current.get('wind_kph')
            })
            
        return pd.DataFrame(current_weather_list)

    def extract_forecast(self):
        """
        Extracts forecast data and formats it into a Pandas DataFrame.
        """
        if not self.raw_data:
            return pd.DataFrame()
            
        forecast_list = []
        for city_data in self.raw_data:
            city_name = city_data.get('name')
            forecasts = city_data.get('forecast', [])
            
            for day in forecasts:
                forecast_list.append({
                    "City": city_name,
                    "Date": day.get('date'),
                    "Max Temp (C)": day.get('max_temp_c'),
                    "Min Temp (C)": day.get('min_temp_c'),
                    "Rain Chance (%)": day.get('rain_chance')
                })
                
        return pd.DataFrame(forecast_list)
