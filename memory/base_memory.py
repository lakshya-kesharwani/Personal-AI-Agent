"""
Base Memory

Defines the interface for all memory implementations.
"""

from abc import ABC, abstractmethod


class BaseMemory(ABC):

    @abstractmethod
    def add(self, role: str, content: str):
        """
        Add a message to memory.
        """
        pass

    @abstractmethod
    def get_messages(self):
        """
        Return all stored messages.
        """
        pass

    @abstractmethod
    def clear(self):
        """
        Clear memory.
        """
        pass