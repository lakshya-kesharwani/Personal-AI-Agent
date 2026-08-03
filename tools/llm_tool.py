"""
LLM Tool

Generates responses using Qwen.
"""

from core.task import Task
from tools.base_tool import BaseTool
from llm.qwen import QwenLLM


class LLMTool(BaseTool):

    def __init__(self):

        self.llm = QwenLLM()

    @property
    def name(self) -> str:
        return "llm"

    @property
    def description(self) -> str:
        return "Generates responses using the language model."

    @property
    def category(self) -> str:
        return "language"

    def execute(self, task: Task) -> dict:

        conversation = task.context.get(
            "conversation",
            ""
        )

        context = task.context.get(
            "context",
            ""
        )

        prompt = f"""
You are Jarvis V8, a helpful AI assistant.

=========================
Conversation History
=========================

{conversation}

"""

        if context:

            prompt += f"""
=========================
Retrieved Context
=========================

{context}

"""

        prompt += f"""
=========================
User Question
=========================

{task.query}

=========================
Instructions
=========================

- If retrieved context is available, use it.
- Otherwise answer normally.
- If the context doesn't contain the answer, say so honestly.
- Be clear and concise.

Answer:
"""

        answer = self.llm.ask(prompt)

        return {
            "answer": answer
        }