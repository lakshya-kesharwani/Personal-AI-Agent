"""
Base Planner

Defines the interface for all planners.
"""

from abc import ABC, abstractmethod

from core.task import Task
from core.plan import Plan


class BasePlanner(ABC):

    @abstractmethod
    def create_plan(self, task: Task) -> Plan:
        """
        Create an execution plan from a task.
        """
        pass