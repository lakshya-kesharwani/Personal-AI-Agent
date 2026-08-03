"""
Plan Step

Represents one step in an execution plan.
"""

from dataclasses import dataclass


@dataclass
class PlanStep:
    """
    Represents a single step that the Agent must execute.
    """

    tool: str

    input_key: str = "query"

    output_key: str = "result"

    description: str = ""