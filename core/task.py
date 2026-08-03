"""
Task

Represents a user's request.
"""

from dataclasses import dataclass, field


@dataclass
class Task:
    """
    Represents a task for the AI Agent.
    """

    query: str

    metadata: dict = field(default_factory=dict)

    context: dict = field(default_factory=dict)