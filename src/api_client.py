import json
import os
import requests

class WeatherAPIClient:
    def __init__(self, use_simulation=True, simulation_data_path="data/sample_weather_data.json"):
        """
        Initializes the API client.
        :param use_simulation: If True, uses local JSON data instead of a live API.
        :param simulation_data_path: Path to the local JSON file for simulation.
        """
        self.use_simulation = use_simulation
        self.simulation_data_path = simulation_data_path
        self.api_key = os.getenv("OPENWEATHER_API_KEY")

    def get_weather_data(self):
        """
        Fetches weather data either from a simulated file or a real API.
        """
        if self.use_simulation:
            print("[INFO] Running in SIMULATION MODE. Fetching data from local file...")
            try:
                with open(self.simulation_data_path, 'r') as file:
                    data = json.load(file)
                    return data['cities']
            except FileNotFoundError:
                print(f"[ERROR] Simulation data file not found at {self.simulation_data_path}")
                return []
        else:
            print("[INFO] Running in LIVE API MODE.")
            # Example implementation for a live API call
            # For demonstration, we will just return empty list if key is missing
            if not self.api_key or self.api_key == "your_api_key_here":
                print("[ERROR] API Key is missing. Switch to simulation mode or add a valid key in .env")
                return []
            
            # This is where you would make a real request:
            # response = requests.get(f"http://api.weatherapi.com/v1/forecast.json?key={self.api_key}&q=London&days=3")
            # return [response.json()]
            
            print("[WARNING] Live API implementation requires a valid endpoint and paid/free subscription.")
            return []
