"""
Personal AI Agent V2
"""

from router.router import ToolRouter
from tools.registry import ToolRegistry

from llm.qwen import QwenLLM
from memory.chat_memory import ChatMemory


class PersonalAIAgent:

    def __init__(self):

        self.router = ToolRouter()
        self.registry = ToolRegistry()

        self.memory = ChatMemory()
        self.llm = QwenLLM()

    def chat(self, question):

        route = self.router.route(question)

        tool_name = route["tool"]
        tool_input = route["input"]

        # ==========================
        # CALCULATOR
        # ==========================

        if tool_name == "CALCULATOR":

            tool = self.registry.get_tool("CALCULATOR")

            answer = tool.calculate(tool_input)

            self.memory.add(question, answer)

            return answer

        # ==========================
        # RAG
        # ==========================

        elif tool_name == "RAG":

            rag = self.registry.get_tool("RAG")

            context = rag.search(tool_input)

            history = self.memory.get_history()

            prompt = f"""
You are a helpful personal AI assistant.

Conversation History:

{history}

Document Context:

{context}

Question:

{question}

Answer clearly and simply.

If the answer is not present in the document,
say that it could not be found.
"""

            answer = self.llm.ask(prompt)

            self.memory.add(question, answer)

            return answer

        # ==========================
        # CHAT
        # ==========================

        else:

            history = self.memory.get_history()

            prompt = f"""
Conversation History:

{history}

User:

{question}

Reply naturally.
"""

            answer = self.llm.ask(prompt)

            self.memory.add(question, answer)

            return answer