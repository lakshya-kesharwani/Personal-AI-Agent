"""
Chat Memory

Stores short-term conversation history.
"""

from memory.base_memory import BaseMemory
from core.message import Message


class ChatMemory(BaseMemory):

    def __init__(self):

        self.messages: list[Message] = []

    def add(self, role: str, content: str):

        self.messages.append(
            Message(
                role=role,
                content=content
            )
        )

    def get_messages(self):

        return self.messages

    def get_conversation(self) -> str:

        if not self.messages:
            return ""

        conversation = []

        for message in self.messages:

            conversation.append(
                f"{message.role}: {message.content}"
            )

        return "\n".join(conversation)

    def clear(self):

        self.messages.clear()