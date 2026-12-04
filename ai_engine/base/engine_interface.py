"""
Engine Interface

TODO: Define the contract all AI engines must implement.
"""

from abc import ABC, abstractmethod
from typing import Any


class EngineInterface(ABC):
    """Interface contract for AI engines."""

    @abstractmethod
    def initialize(self, *args, **kwargs) -> None:
        """TODO: Implement engine initialization."""
        raise NotImplementedError

    @abstractmethod
    def process(self, input_data: Any) -> Any:
        """TODO: Implement engine processing logic."""
        raise NotImplementedError
