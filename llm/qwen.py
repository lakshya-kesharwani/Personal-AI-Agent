"""
Qwen LLM Wrapper
"""

from langchain_ollama import ChatOllama

from config import OLLAMA_MODEL


class QwenLLM:

    def __init__(self):

        print("🤖 Loading Qwen...")

        self.llm = ChatOllama(
            model=OLLAMA_MODEL
        )

    def ask(self, prompt):

        response = self.llm.invoke(prompt)

        return response.content