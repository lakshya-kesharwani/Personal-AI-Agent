import os

print("Current Working Directory:", os.getcwd())

from tools.registry import ToolRegistry

registry = ToolRegistry()

print(registry.list_tools())