"""
Calculator Tool

Safely evaluates mathematical expressions.
"""

import math

from core.task import Task
from tools.base_tool import BaseTool


class CalculatorTool(BaseTool):

    @property
    def name(self) -> str:
        return "calculator"

    @property
    def description(self) -> str:
        return "Evaluates mathematical expressions."

    @property
    def category(self) -> str:
        return "math"

    def execute(self, task: Task) -> dict:

        expression = task.query

        allowed = {
            "__builtins__": {},

            "abs": abs,
            "round": round,
            "pow": pow,

            "sqrt": math.sqrt,
            "sin": math.sin,
            "cos": math.cos,
            "tan": math.tan,

            "pi": math.pi,
            "e": math.e,
        }

        try:
            result = eval(expression, allowed)

            return {
                "answer": str(result)
            }

        except Exception:
            return {
                "answer": "Invalid mathematical expression."
            }