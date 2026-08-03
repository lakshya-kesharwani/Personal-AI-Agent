"""
Enums used across Jarvis.
"""

from enum import Enum


class IntentType(Enum):

    CHAT = "chat"

    RAG = "rag"

    CALCULATOR = "calculator"

    WEB_SEARCH = "web_search"

    PYTHON = "python"

    FILE = "file"

    UNKNOWN = "unknown"