"""
Weather Agent - Fetches current and forecast weather data using Open-Meteo API
"""
import requests
from typing import Dict, Optional


class WeatherAgent:
    """Agent responsible for fetching weather information"""
    
    def __init__(self):
        self.base_url = "https://api.open-meteo.com/v1/forecast"
    
    def get_weather(self, latitude: float, longitude: float) -> Dict:
        """
        Get current and forecast weather for given coordinates
        
        Args:
            latitude: Latitude of the location
            longitude: Longitude of the location
            
        Returns:
            Dictionary containing weather information
        """
        try:
            params = {
                "latitude": latitude,
                "longitude": longitude,
                "current": "temperature_2m,weather_code,wind_speed_10m",
                "hourly": "temperature_2m,weather_code",
                "daily": "temperature_2m_max,temperature_2m_min,weather_code",
                "timezone": "auto",
                "forecast_days": 7
            }
            
            response = requests.get(self.base_url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            # Format the response
            current = data.get("current", {})
            daily = data.get("daily", {})
            
            weather_info = {
                "current": {
                    "temperature": current.get("temperature_2m", "N/A"),
                    "weather_code": current.get("weather_code", "N/A"),
                    "wind_speed": current.get("wind_speed_10m", "N/A"),
                    "time": current.get("time", "N/A")
                },
                "forecast": {
                    "dates": daily.get("time", []),
                    "max_temperatures": daily.get("temperature_2m_max", []),
                    "min_temperatures": daily.get("temperature_2m_min", []),
                    "weather_codes": daily.get("weather_code", [])
                }
            }
            
            return {
                "success": True,
                "data": weather_info
            }
            
        except requests.exceptions.RequestException as e:
            return {
                "success": False,
                "error": f"Failed to fetch weather data: {str(e)}"
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"Unexpected error: {str(e)}"
            }
    
    def format_weather_response(self, weather_data: Dict) -> str:
        """
        Format weather data into a human-readable string
        
        Args:
            weather_data: Weather data dictionary
            
        Returns:
            Formatted string
        """
        if not weather_data.get("success"):
            return f"Weather information unavailable: {weather_data.get('error', 'Unknown error')}"
        
        data = weather_data["data"]
        current = data["current"]
        forecast = data["forecast"]
        
        # Weather code descriptions (simplified)
        weather_descriptions = {
            0: "Clear sky", 1: "Mainly clear", 2: "Partly cloudy",
            3: "Overcast", 45: "Foggy", 48: "Depositing rime fog",
            51: "Light drizzle", 53: "Moderate drizzle", 55: "Dense drizzle",
            61: "Slight rain", 63: "Moderate rain", 65: "Heavy rain",
            71: "Slight snow", 73: "Moderate snow", 75: "Heavy snow",
            80: "Slight rain showers", 81: "Moderate rain showers", 82: "Violent rain showers",
            85: "Slight snow showers", 86: "Heavy snow showers",
            95: "Thunderstorm", 96: "Thunderstorm with slight hail", 99: "Thunderstorm with heavy hail"
        }
        
        current_weather = weather_descriptions.get(current["weather_code"], "Unknown")
        
        result = f"**Current Weather:**\n"
        result += f"Temperature: {current['temperature']}°C\n"
        result += f"Condition: {current_weather}\n"
        result += f"Wind Speed: {current['wind_speed']} km/h\n\n"
        
        result += f"**7-Day Forecast:**\n"
        dates = forecast["dates"][:7]  # Next 7 days
        max_temps = forecast["max_temperatures"][:7]
        min_temps = forecast["min_temperatures"][:7]
        codes = forecast["weather_codes"][:7]
        
        for i in range(min(len(dates), 7)):
            date = dates[i]
            max_temp = max_temps[i]
            min_temp = min_temps[i]
            code = codes[i]
            condition = weather_descriptions.get(code, "Unknown")
            result += f"{date}: {min_temp}°C - {max_temp}°C, {condition}\n"
        
        return result

