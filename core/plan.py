"""
Plan

Represents a complete execution plan.
"""

from dataclasses import dataclass, field

from core.plan_step import PlanStep


@dataclass
class Plan:
    """
    A sequence of execution steps.
    """

    steps: list[PlanStep] = field(default_factory=list)