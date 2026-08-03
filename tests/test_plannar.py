from agent.planner import Planner
from core.task import Task

planner = Planner()

queries = [
    "125*87",
    "What is projectile motion?",
    "Hello"
]

for q in queries:

    task = Task(query=q)

    plan = planner.create_plan(task)

    print(f"\nQuery: {q}")

    for step in plan.steps:
        print(step.tool)