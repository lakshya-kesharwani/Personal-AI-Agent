"""
Default Planner

Creates an execution plan for a given task.
"""

from agent.base_planner import BasePlanner

from core.task import Task
from core.plan import Plan
from core.plan_step import PlanStep


class Planner(BasePlanner):

    def create_plan(self, task: Task) -> Plan:

        query = task.query.lower().strip()

        # ===========================
        # Calculator
        # ===========================

        calculator_keywords = [
            "+", "-", "*", "/", "%",
            "sqrt", "power", "^"
        ]

        if any(keyword in query for keyword in calculator_keywords):

            return Plan(
                steps=[
                    PlanStep(
                        tool="calculator",
                        description="Solve mathematical expression"
                    )
                ]
            )

        # ===========================
        # Physics / RAG
        # ===========================

        rag_keywords = [
            "projectile",
            "physics",
            "centripetal",
            "circular motion",
            "velocity",
            "acceleration",
            "force",
            "gravity",
            "motion"
        ]

        if any(keyword in query for keyword in rag_keywords):

            return Plan(
                steps=[
                    PlanStep(
                        tool="rag",
                        description="Retrieve relevant context"
                    ),
                    PlanStep(
                        tool="llm",
                        description="Generate final answer"
                    )
                ]
            )

        # ===========================
        # General Conversation
        # ===========================

        return Plan(
            steps=[
                PlanStep(
                    tool="llm",
                    description="General conversation"
                )
            ]
        )