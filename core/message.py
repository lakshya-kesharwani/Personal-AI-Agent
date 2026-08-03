"""
Message Object

Represents a single message in a conversation.
"""

from dataclasses import dataclass


@dataclass
class Message:
    role: str
    content: str