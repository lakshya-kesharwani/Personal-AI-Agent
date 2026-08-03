from tools.calculator_tool import CalculatorTool
from core.task import Task

tool = CalculatorTool()

task = Task(query="125*87")

print(tool.execute(task))