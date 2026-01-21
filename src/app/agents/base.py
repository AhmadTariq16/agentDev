"""
Base agent interface.
"""
from abc import ABC, abstractmethod
from typing import Any, Dict


class BaseAgent(ABC):
    """
    Base class for AI agents.
    """
    
    def __init__(self, name: str):
        """Initialize the agent."""
        self.name = name
    
    @abstractmethod
    async def run(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Run the agent with input data.
        
        Args:
            input_data: Input data for the agent
            
        Returns:
            Agent output
        """
        pass
