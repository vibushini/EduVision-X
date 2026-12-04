"""
Base Agent

TODO: Define shared behavior for all agents in the system.
"""

from abc import ABC, abstractmethod


class BaseAgent(ABC):
    """Abstract base class for all agents."""

    def __init__(self, name: str = ""):
        self.name = name

    @abstractmethod
    def act(self, *args, **kwargs):
        """TODO: Implement agent behavior."""
        raise NotImplementedError
