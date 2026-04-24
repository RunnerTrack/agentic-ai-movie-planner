import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    """Configuration for the Agentic-AI Orchestrator"""
    
    # OpenAI API
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    OPENAI_MODEL = "gpt-4o-mini"  # Cost-effective model
    
    # Weather API (free, no key needed)
    WEATHER_API_URL = "https://wttr.in/{city}?format=j1"
    
    # Default settings
    DEFAULT_CITY = "Frankfurt"
    MAX_RETRIES = 3
    
    @classmethod
    def validate(cls):
        """Validate required configuration"""
        if not cls.OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY not found in environment variables")
        return True