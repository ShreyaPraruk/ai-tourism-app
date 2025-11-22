"""
Places Agent - Fetches tourist attractions using Nominatim and Overpass APIs
"""
import requests
from typing import Dict, List, Optional


class PlacesAgent:
    """Agent responsible for fetching tourist attractions and places of interest"""
    
    def __init__(self):
        self.nominatim_url = "https://nominatim.openstreetmap.org/search"
        self.overpass_url = "https://overpass-api.de/api/interpreter"
        self.headers = {
            "User-Agent": "Tourism-AI-Agent/1.0"
        }
    
    def get_coordinates(self, place_name: str) -> Optional[Dict]:
        """
        Get coordinates for a place using Nominatim API
        
        Args:
            place_name: Name of the place
            
        Returns:
            Dictionary with latitude and longitude, or None if not found
        """
        try:
            params = {
                "q": place_name,
                "format": "json",
                "limit": 1
            }
            
            response = requests.get(
                self.nominatim_url,
                params=params,
                headers=self.headers,
                timeout=10
            )
            response.raise_for_status()
            data = response.json()
            
            if not data:
                return None
            
            result = data[0]
            return {
                "latitude": float(result.get("lat", 0)),
                "longitude": float(result.get("lon", 0)),
                "display_name": result.get("display_name", place_name)
            }
            
        except requests.exceptions.RequestException as e:
            print(f"Error fetching coordinates: {str(e)}")
            return None
        except (KeyError, IndexError, ValueError) as e:
            print(f"Error parsing coordinates: {str(e)}")
            return None
    
    def get_tourist_attractions(self, latitude: float, longitude: float, limit: int = 5) -> Dict:
        """
        Get tourist attractions near given coordinates using Overpass API
        
        Args:
            latitude: Latitude of the location
            longitude: Longitude of the location
            limit: Maximum number of attractions to return (default: 5)
            
        Returns:
            Dictionary containing list of tourist attractions
        """
        try:
            # Overpass QL query to find tourist attractions
            # This searches for places tagged with tourism-related tags
            query = f"""[out:json][timeout:25];
(
  node["tourism"](around:5000,{latitude},{longitude});
  way["tourism"](around:5000,{latitude},{longitude});
);
out center meta;
"""
            
            response = requests.post(
                self.overpass_url,
                data={"data": query},
                headers=self.headers,
                timeout=30
            )
            response.raise_for_status()
            data = response.json()
            
            attractions = []
            seen_names = set()
            
            # Parse the response
            elements = data.get("elements", [])
            for element in elements:
                if element.get("type") == "node" or element.get("type") == "way":
                    tags = element.get("tags", {})
                    name = tags.get("name") or tags.get("tourism")
                    
                    if name and name not in seen_names:
                        # Get coordinates from node or way center
                        lat = element.get("lat")
                        lon = element.get("lon")
                        if not lat or not lon:
                            center = element.get("center", {})
                            lat = center.get("lat")
                            lon = center.get("lon")
                        
                        if lat and lon:
                            attraction = {
                                "name": name,
                                "type": tags.get("tourism", "attraction"),
                                "latitude": lat,
                                "longitude": lon,
                                "description": tags.get("description", ""),
                                "website": tags.get("website", ""),
                                "address": tags.get("addr:full", "")
                            }
                            attractions.append(attraction)
                            seen_names.add(name)
                            
                            if len(attractions) >= limit:
                                break
            
            # If we don't have enough results, try a broader search
            if len(attractions) < limit:
                attractions.extend(self._get_additional_places(latitude, longitude, limit - len(attractions), seen_names))
            
            return {
                "success": True,
                "data": attractions[:limit]
            }
            
        except requests.exceptions.RequestException as e:
            return {
                "success": False,
                "error": f"Failed to fetch tourist attractions: {str(e)}"
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"Unexpected error: {str(e)}"
            }
    
    def _get_additional_places(self, latitude: float, longitude: float, limit: int, seen_names: set) -> List[Dict]:
        """Get additional places using a broader search"""
        try:
            # Search for historic places, museums, etc.
            query = f"""[out:json][timeout:25];
(
  node["historic"](around:10000,{latitude},{longitude});
  node["amenity"="museum"](around:10000,{latitude},{longitude});
  node["amenity"="theatre"](around:10000,{latitude},{longitude});
);
out center meta;
"""
            
            response = requests.post(
                self.overpass_url,
                data={"data": query},
                headers=self.headers,
                timeout=30
            )
            response.raise_for_status()
            data = response.json()
            
            attractions = []
            elements = data.get("elements", [])
            
            for element in elements:
                if element.get("type") == "node":
                    tags = element.get("tags", {})
                    name = tags.get("name")
                    
                    if name and name not in seen_names:
                        lat = element.get("lat")
                        lon = element.get("lon")
                        
                        if lat and lon:
                            attraction = {
                                "name": name,
                                "type": tags.get("historic") or tags.get("amenity", "place of interest"),
                                "latitude": lat,
                                "longitude": lon,
                                "description": tags.get("description", ""),
                                "website": tags.get("website", ""),
                                "address": tags.get("addr:full", "")
                            }
                            attractions.append(attraction)
                            seen_names.add(name)
                            
                            if len(attractions) >= limit:
                                break
            
            return attractions
            
        except Exception:
            return []
    
    def format_places_response(self, places_data: Dict) -> str:
        """
        Format places data into a human-readable string
        
        Args:
            places_data: Places data dictionary
            
        Returns:
            Formatted string
        """
        if not places_data.get("success"):
            return f"Tourist attractions information unavailable: {places_data.get('error', 'Unknown error')}"
        
        attractions = places_data["data"]
        
        if not attractions:
            return "No tourist attractions found for this location."
        
        result = f"**Tourist Attractions (up to {len(attractions)}):**\n\n"
        
        for i, attraction in enumerate(attractions, 1):
            result += f"{i}. **{attraction['name']}**\n"
            result += f"   Type: {attraction['type']}\n"
            if attraction.get('description'):
                result += f"   Description: {attraction['description'][:100]}...\n"
            if attraction.get('address'):
                result += f"   Address: {attraction['address']}\n"
            if attraction.get('website'):
                result += f"   Website: {attraction['website']}\n"
            result += "\n"
        
        return result

