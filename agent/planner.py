from openai import OpenAI
from typing import List, Dict, Any
import json
from config import Config

class TaskPlanner:
    """Plans tasks using LLM reasoning"""
    
    def __init__(self):
        self.client = OpenAI(api_key=Config.OPENAI_API_KEY)
    
    def create_plan(self, user_request: str) -> List[Dict[str, Any]]:
        """
        Create a task plan based on user request
        
        Args:
            user_request: User's input (e.g., "I want to watch a movie tonight")
            
        Returns:
            List of planned tasks
        """
        
        system_prompt = """You are a task planning AI for a Movie Night Planner.
        
Your job: Break down the user's request into concrete, executable tasks.

Available tools:
1. get_weather(city) - Check weather to decide indoor/outdoor
2. search_movies(genre) - Find movie recommendations
3. search_food_delivery(city, food_type) - Find food options
4. create_timeline(start_time, activities) - Create a schedule

Rules:
- Always check weather FIRST
- Recommend movies based on user preference or default to "action"
- Suggest food (default: pizza)
- Create a timeline at the END
- Return a JSON array of tasks in execution order

Response format:
[
  {"task": "get_weather", "params": {"city": "Frankfurt"}, "reason": "Check if outdoor viewing possible"},
  {"task": "search_movies", "params": {"genre": "action"}, "reason": "Find suitable movie"},
  ...
]

IMPORTANT: Return ONLY the JSON array, no explanations."""

        try:
            response = self.client.chat.completions.create(
                model=Config.OPENAI_MODEL,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_request}
                ],
                temperature=0.3  # Low temperature for consistent planning
            )
            
            plan_text = response.choices[0].message.content.strip()
            
            # Parse JSON response
            # Remove markdown code blocks if present
            if plan_text.startswith("```"):
                plan_text = plan_text.split("```")[1]
                if plan_text.startswith("json"):
                    plan_text = plan_text[4:]
            
            plan = json.loads(plan_text)
            
            return plan
            
        except json.JSONDecodeError as e:
            # Fallback plan if LLM doesn't return valid JSON
            return [
                {"task": "get_weather", "params": {"city": "Frankfurt"}, "reason": "Check weather conditions"},
                {"task": "search_movies", "params": {"genre": "action"}, "reason": "Find movie recommendations"},
                {"task": "search_food_delivery", "params": {"city": "Frankfurt", "food_type": "pizza"}, "reason": "Find food options"},
            ]
        except Exception as e:
            raise Exception(f"Planning failed: {str(e)}")