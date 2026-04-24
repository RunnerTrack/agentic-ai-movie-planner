#!/usr/bin/env python3
"""
Agentic-AI Movie Night Planner

This demonstrates Agentic-AI concepts:
- Autonomous planning
- Tool orchestration
- Multi-step reasoning
- Context-aware decisions
"""

from agent import AgenticOrchestrator
from config import Config
from utils import AgentLogger
import sys

def main():
    """Main entry point"""
    
    logger = AgentLogger("Main")
    
    # Validate configuration
    try:
        Config.validate()
        logger.success("Configuration validated")
    except ValueError as e:
        logger.error(str(e))
        logger.info("Please create a .env file with your OPENAI_API_KEY")
        sys.exit(1)
    
    # Create orchestrator
    orchestrator = AgenticOrchestrator()
    
    print("\n" + "🎬"*30)
    print("  AGENTIC-AI MOVIE NIGHT PLANNER")
    print("🎬"*30 + "\n")
    
    # Example requests
    examples = [
        "I want to watch a movie tonight",
        "Plan a movie night with friends - we love sci-fi",
        "Movie night tonight, I'm in the mood for comedy and sushi"
    ]
    
    print("Example requests:")
    for i, ex in enumerate(examples, 1):
        print(f"  {i}. {ex}")
    
    print("\n" + "-"*60 + "\n")
    
    # Interactive mode
    while True:
        try:
            user_input = input("Your request (or 'quit' to exit): ").strip()
            
            if user_input.lower() in ['quit', 'exit', 'q']:
                logger.info("Goodbye! 👋")
                break
            
            if not user_input:
                continue
            
            # Run the agentic orchestrator
            result = orchestrator.run(user_input)
            
            print("\n" + "="*60)
            print(result)
            print("="*60 + "\n")
            
        except KeyboardInterrupt:
            print("\n")
            logger.info("Interrupted by user")
            break
        except Exception as e:
            logger.error(f"Error: {str(e)}")
            continue

if __name__ == "__main__":
    main()