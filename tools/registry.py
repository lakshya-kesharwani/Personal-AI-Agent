"""
Tool Registry

Stores and manages all available tools.
"""

from tools.base_tool import BaseTool

from tools.calculator_tool import CalculatorTool
from tools.rag_tool import RAGTool
from tools.llm_tool import LLMTool


class ToolRegistry:

    def __init__(self):

        self._tools = {}

        self._register_default_tools()

    def _register_default_tools(self):

        self.register(CalculatorTool())
        self.register(RAGTool())
        self.register(LLMTool())

    def register(self, tool: BaseTool):

        self._tools[tool.name] = tool

    def get(self, name: str) -> BaseTool | None:

        return self._tools.get(name)

    def list_tools(self) -> list[str]:

        return list(self._tools.keys())