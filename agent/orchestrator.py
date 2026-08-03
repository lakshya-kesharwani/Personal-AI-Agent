"""
Orchestrator

Main brain of Jarvis V8.
Coordinates the complete execution pipeline.
"""

from core.task import Task

from agent.planner import Planner
from agent.executor import Executor
from agent.responder import Responder

from memory.memory_manager import MemoryManager

from tools.registry import ToolRegistry


class Orchestrator:

    def __init__(self):

        self.registry = ToolRegistry()

        self.memory = MemoryManager()

        self.planner = Planner()

        self.executor = Executor(
            self.registry
        )

        self.responder = Responder()

    def run(self, query: str) -> str:

        # ==========================
        # Store User Message
        # ==========================

        self.memory.add_user_message(query)

        # ==========================
        # Create Task
        # ==========================

        task = Task(query=query)

        # Give conversation history to the task
        task.context["conversation"] = (
            self.memory.get_conversation()
        )

        # ==========================
        # Planning
        # ==========================

        plan = self.planner.create_plan(task)

        # ==========================
        # Execution
        # ==========================

        result = self.executor.execute(
            task,
            plan
        )

        # ==========================
        # Final Response
        # ==========================

        response = self.responder.create_response(
            result
        )

        # ==========================
        # Save AI Response
        # ==========================

        self.memory.add_assistant_message(
            response
        )

        return response