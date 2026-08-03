"""
Base Tool

Every tool in Jarvis V8 must inherit from this class.
"""

from abc import ABC, abstractmethod

from core.task import Task


class BaseTool(ABC):

    @property
    @abstractmethod
    def name(self) -> str:
        """
        Unique name of the tool.
        """
        pass

    @property
    @abstractmethod
    def description(self) -> str:
        """
        Description of what the tool does.
        """
        pass

    @property
    def category(self) -> str:
        """
        Category of the tool.
        """
        return "general"

    @abstractmethod
    def execute(self, task: Task) -> dict:
        """
        Execute the tool.

        Args:
            task: Complete task object.

        Returns:
            Dictionary containing tool output.
        """
        pass