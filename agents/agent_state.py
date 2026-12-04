"""
Agent State

TODO: Define the shared state object passed between agents.
"""

from dataclasses import dataclass, field
from typing import Any, Dict, List


@dataclass
class AgentState:
    """TODO: Define fields tracked across the agent workflow."""

    context: Dict[str, Any] = field(default_factory=dict)
    history: List[Any] = field(default_factory=list)
