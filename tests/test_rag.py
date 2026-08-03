from tools.rag_tool import RAGTool
from core.task import Task

tool = RAGTool()

task = Task(query="What is projectile motion?")

result = tool.execute(task)

print(result.keys())
print(result["context"][:300])