"""
Parent Tourism AI Agent - Orchestrates the entire tourism system
"""
from weather_agent import WeatherAgent
from places_agent import PlacesAgent
from typing import Dict, Optional


class TourismAgent:
    """Parent agent that coordinates Weather and Places agents"""
    
    def __init__(self):
        self.weather_agent = WeatherAgent()
        self.places_agent = PlacesAgent()
    
    def process_query(self, place_name: str) -> Dict:
        """
        Process a tourism query for a given place
        
        Args:
            place_name: Name of the place to get information about
            
        Returns:
            Dictionary containing weather and places information
        """
        # Step 1: Get coordinates for the place
        coordinates = self.places_agent.get_coordinates(place_name)
        
        if not coordinates:
            return {
                "success": False,
                "error": "I don't know if this place exists. Please check the spelling and try again.",
                "place": place_name
            }
        
        latitude = coordinates["latitude"]
        longitude = coordinates["longitude"]
        display_name = coordinates["display_name"]
        
        # Step 2: Get weather information (Child Agent 1)
        weather_data = self.weather_agent.get_weather(latitude, longitude)
        
        # Step 3: Get tourist attractions (Child Agent 2)
        places_data = self.places_agent.get_tourist_attractions(latitude, longitude, limit=5)
        
        # Step 4: Compile results
        result = {
            "success": True,
            "place": display_name,
            "coordinates": {
                "latitude": latitude,
                "longitude": longitude
            },
            "weather": weather_data,
            "attractions": places_data
        }
        
        return result
    
    def format_response(self, result: Dict) -> str:
        """
        Format the complete response for the user
        
        Args:
            result: Result dictionary from process_query
            
        Returns:
            Formatted string response
        """
        if not result.get("success"):
            return result.get("error", "An error occurred while processing your request.")
        
        response = f"🌍 **Tourism Information for: {result['place']}**\n"
        response += f"📍 Coordinates: {result['coordinates']['latitude']:.4f}, {result['coordinates']['longitude']:.4f}\n\n"
        response += "=" * 60 + "\n\n"
        
        # Weather information
        response += "🌤️ **WEATHER INFORMATION**\n"
        response += "-" * 60 + "\n"
        response += self.weather_agent.format_weather_response(result["weather"])
        response += "\n" + "=" * 60 + "\n\n"
        
        # Tourist attractions
        response += "🏛️ **TOURIST ATTRACTIONS**\n"
        response += "-" * 60 + "\n"
        response += self.places_agent.format_places_response(result["attractions"])
        response += "\n" + "=" * 60 + "\n"
        
        return response

