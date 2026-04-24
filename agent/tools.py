import requests
from typing import Dict, Any
import json

class ToolKit:
    """Available tools for the agent"""
    
    @staticmethod
    def get_weather(city: str = "Frankfurt") -> Dict[str, Any]:
        """
        Get current weather for a city
        
        Args:
            city: City name
            
        Returns:
            Weather information
        """
        try:
            url = f"https://wttr.in/{city}?format=j1"
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            
            data = response.json()
            current = data['current_condition'][0]
            
            return {
                "success": True,
                "city": city,
                "temperature": current['temp_C'],
                "condition": current['weatherDesc'][0]['value'],
                "humidity": current['humidity'],
                "recommendation": "indoor" if int(current['temp_C']) < 15 or "rain" in current['weatherDesc'][0]['value'].lower() else "outdoor"
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "recommendation": "indoor"
            }
    
    @staticmethod
    def search_movies(genre: str = "action") -> Dict[str, Any]:
        """
        Simulate movie search (in real app, use TMDB API)
        
        Args:
            genre: Movie genre
            
        Returns:
            Movie recommendations
        """
        # Simulated movie database
        movies = {
            "action": ["Inception", "The Dark Knight", "Mad Max: Fury Road"],
            "comedy": ["The Grand Budapest Hotel", "Superbad", "Knives Out"],
            "drama": ["The Shawshank Redemption", "Parasite", "1917"],
            "scifi": ["Interstellar", "Blade Runner 2049", "Arrival"]
        }
        
        recommended = movies.get(genre.lower(), movies["action"])
        
        return {
            "success": True,
            "genre": genre,
            "recommendations": recommended,
            "top_pick": recommended[0]
        }
    
    @staticmethod
    def search_food_delivery(city: str = "Frankfurt", food_type: str = "pizza") -> Dict[str, Any]:
        """
        Simulate food delivery search
        
        Args:
            city: City name
            food_type: Type of food
            
        Returns:
            Restaurant recommendations
        """
        # Simulated restaurant database
        restaurants = {
            "pizza": [
                {"name": "Da Mario", "rating": 4.5, "delivery_time": "20-30 min"},
                {"name": "Pizza Express", "rating": 4.2, "delivery_time": "25-35 min"},
                {"name": "Bella Napoli", "rating": 4.7, "delivery_time": "30-40 min"}
            ],
            "sushi": [
                {"name": "Sushi Palace", "rating": 4.6, "delivery_time": "25-35 min"},
                {"name": "Tokyo Express", "rating": 4.3, "delivery_time": "20-30 min"}
            ]
        }
        
        options = restaurants.get(food_type.lower(), restaurants["pizza"])
        
        return {
            "success": True,
            "city": city,
            "food_type": food_type,
            "restaurants": options,
            "top_pick": options[0]
        }
    
    @staticmethod
    def create_timeline(start_time: str, activities: list) -> Dict[str, Any]:
        """
        Create a timeline for activities
        
        Args:
            start_time: Start time (e.g., "18:30")
            activities: List of activities with durations
            
        Returns:
            Timeline
        """
        from datetime import datetime, timedelta
        
        try:
            current_time = datetime.strptime(start_time, "%H:%M")
            schedule = []
            
            for activity in activities:
                schedule.append({
                    "time": current_time.strftime("%H:%M"),
                    "activity": activity["name"]
                })
                current_time += timedelta(minutes=activity["duration"])
            
            return {
                "success": True,
                "schedule": schedule,
                "end_time": current_time.strftime("%H:%M")
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }

# Tool registry for the LLM
TOOL_DEFINITIONS = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get current weather information for a city to decide indoor/outdoor activities",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "City name (e.g., 'Frankfurt', 'Berlin')"
                    }
                },
                "required": ["city"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "search_movies",
            "description": "Search for movie recommendations by genre",
            "parameters": {
                "type": "object",
                "properties": {
                    "genre": {
                        "type": "string",
                        "description": "Movie genre (action, comedy, drama, scifi)"
                    }
                },
                "required": ["genre"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "search_food_delivery",
            "description": "Search for food delivery options",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "City name"
                    },
                    "food_type": {
                        "type": "string",
                        "description": "Type of food (pizza, sushi, burger, etc.)"
                    }
                },
                "required": ["city", "food_type"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "create_timeline",
            "description": "Create a timeline schedule for activities",
            "parameters": {
                "type": "object",
                "properties": {
                    "start_time": {
                        "type": "string",
                        "description": "Start time in HH:MM format (e.g., '18:30')"
                    },
                    "activities": {
                        "type": "array",
                        "description": "List of activities with name and duration in minutes",
                        "items": {
                            "type": "object",
                            "properties": {
                                "name": {"type": "string"},
                                "duration": {"type": "integer"}
                            }
                        }
                    }
                },
                "required": ["start_time", "activities"]
            }
        }
    }
]