from tools.llm_tool import LLMTool
from core.task import Task

tool = LLMTool()

task = Task(query="Hello")

print(tool.execute(task))