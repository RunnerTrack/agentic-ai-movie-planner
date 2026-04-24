from openai import OpenAI
from typing import Dict, Any, List
import json
from config import Config
from utils import AgentLogger
from .planner import TaskPlanner
from .tools import ToolKit, TOOL_DEFINITIONS

class AgenticOrchestrator:
    """
    The main Agentic-AI orchestrator
    
    This is what makes it "Agentic":
    1. Plans tasks autonomously
    2. Executes tools in sequence
    3. Reasons about results
    4. Makes decisions based on context
    5. Can retry/adapt if needed
    """
    
    def __init__(self):
        self.client = OpenAI(api_key=Config.OPENAI_API_KEY)
        self.logger = AgentLogger("Orchestrator")
        self.planner = TaskPlanner()
        self.toolkit = ToolKit()
        self.conversation_history = []
        self.execution_results = {}
    
    def execute_tool(self, tool_name: str, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """Execute a tool and return results"""
        
        tool_map = {
            "get_weather": self.toolkit.get_weather,
            "search_movies": self.toolkit.search_movies,
            "search_food_delivery": self.toolkit.search_food_delivery,
            "create_timeline": self.toolkit.create_timeline
        }
        
        if tool_name not in tool_map:
            return {"success": False, "error": f"Unknown tool: {tool_name}"}
        
        try:
            result = tool_map[tool_name](**parameters)
            return result
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def run(self, user_request: str) -> str:
        """
        Main execution loop - This is the Agentic behavior
        
        Args:
            user_request: User's input
            
        Returns:
            Final formatted response
        """
        
        self.logger.info(f"📥 User Request: {user_request}")
        print("\n" + "="*60)
        
        # Step 1: PLANNING (Agentic behavior)
        self.logger.step(1, "Creating execution plan...")
        plan = self.planner.create_plan(user_request)
        
        self.logger.info(f"📋 Plan created: {len(plan)} tasks")
        for i, task in enumerate(plan, 1):
            self.logger.info(f"   {i}. {task['task']} - {task.get('reason', 'No reason')}")
        
        print("-"*60)
        
        # Step 2: EXECUTION (Agentic behavior)
        self.logger.step(2, "Executing tasks autonomously...")
        
        for i, task in enumerate(plan, 1):
            task_name = task['task']
            params = task.get('params', {})
            
            self.logger.info(f"🔧 Executing: {task_name} with {params}")
            
            result = self.execute_tool(task_name, params)
            self.execution_results[task_name] = result
            
            if result.get('success'):
                self.logger.success(f"{task_name} completed")
            else:
                self.logger.error(f"{task_name} failed: {result.get('error')}")
        
        print("-"*60)
        
        # Step 3: SYNTHESIS (Agentic behavior)
        self.logger.step(3, "Synthesizing results into final plan...")
        
        final_response = self._synthesize_response(user_request)
        
        print("="*60)
        
        return final_response
    
    def _synthesize_response(self, user_request: str) -> str:
        """
        Use LLM to synthesize all results into a coherent response
        This demonstrates reasoning and decision-making
        """
        
        synthesis_prompt = f"""You are synthesizing the results of a Movie Night planning session.

User Request: {user_request}

Execution Results:
{json.dumps(self.execution_results, indent=2)}

Create a beautiful, formatted Movie Night Plan with:
1. 🎬 Movie recommendation
2. 🌤️ Weather-based location advice
3. 🍕 Food suggestion
4. ⏰ Timeline (if available)

Use emojis and make it engaging. Format as a clear plan the user can follow.
"""
        
        try:
            response = self.client.chat.completions.create(
                model=Config.OPENAI_MODEL,
                messages=[
                    {"role": "system", "content": "You are a helpful movie night planning assistant. Be enthusiastic and clear."},
                    {"role": "user", "content": synthesis_prompt}
                ],
                temperature=0.7
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            # Fallback manual synthesis
            weather = self.execution_results.get('get_weather', {})
            movies = self.execution_results.get('search_movies', {})
            food = self.execution_results.get('search_food_delivery', {})
            
            response = "🎬 MOVIE NIGHT PLAN\n"
            response += "="*60 + "\n\n"
            
            if weather.get('success'):
                response += f"🌤️ Weather: {weather['condition']} ({weather['temperature']}°C)\n"
                response += f"📍 Recommendation: {weather['recommendation'].upper()} viewing\n\n"
            
            if movies.get('success'):
                response += f"🎥 Movie: {movies['top_pick']}\n"
                response += f"Genre: {movies['genre']}\n\n"
            
            if food.get('success'):
                top = food['top_pick']
                response += f"🍕 Food: {top['name']} (⭐ {top['rating']})\n"
                response += f"Delivery: {top['delivery_time']}\n\n"
            
            response += "Enjoy your movie night! 🎉"
            
            return response