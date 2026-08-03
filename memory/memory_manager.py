"""
Memory Manager

Controls all memory operations for the AI Agent.
"""

from memory.chat_memory import ChatMemory


class MemoryManager:

    def __init__(self):

        self.chat_memory = ChatMemory()

    def add_user_message(self, content: str):

        self.chat_memory.add(
            role="user",
            content=content
        )

    def add_assistant_message(self, content: str):

        self.chat_memory.add(
            role="assistant",
            content=content
        )

    def get_conversation(self) -> str:

        return self.chat_memory.get_conversation()

    def get_messages(self):

        return self.chat_memory.get_messages()

    def clear(self):

        self.chat_memory.clear()