"""
Executor

Executes a plan by calling the required tools.
"""

from tools.registry import ToolRegistry

from core.task import Task
from core.plan import Plan
from core.tool_result import ToolResult


class Executor:

    def __init__(self, registry: ToolRegistry):

        self.registry = registry

    def execute(
        self,
        task: Task,
        plan: Plan
    ) -> ToolResult:

        last_output = {}

        for step in plan.steps:

            tool = self.registry.get(step.tool)

            if tool is None:

                return ToolResult(
                    success=False,
                    output={
                        "error": f"Tool '{step.tool}' not found."
                    }
                )

            tool_output = tool.execute(task)

            # Merge tool output into task context
            task.context.update(tool_output)

            last_output = tool_output

        return ToolResult(
            success=True,
            output=last_output
        )