"""
Tool Result

Represents the output returned by any tool.
"""

from dataclasses import dataclass, field
from typing import Any


@dataclass
class ToolResult:
    """
    Standard result returned by the Executor.
    """

    success: bool

    output: Any = None

    error: str | None = None

    metadata: dict = field(default_factory=dict)