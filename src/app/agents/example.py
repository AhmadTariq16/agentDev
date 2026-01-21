"""
Example agent implementation using Google ADK.
This is a placeholder - replace with your actual ADK agent.
"""
from src.app.agents.base import BaseAgent


class ExampleAgent(BaseAgent):
    """
    Example agent - replace this with your Google ADK agent.
    """
    
    def __init__(self):
        super().__init__(name="example_agent")
    
    async def run(self, input_data: dict) -> dict:
        """
        Run the agent.
        
        TODO: Integrate with Google ADK here.
        Example:
            from google.adk import Agent
            agent = Agent(...)
            return await agent.run(input_data)
        """
        return {
            "status": "success",
            "message": "Agent is ready - integrate Google ADK here",
            "input": input_data
        }
