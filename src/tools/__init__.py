"""
Example tool definitions organized by domain.

Each module exports a list of ToolDefinition objects.
"""

from .core import CORE_TOOLS
from .file_system import FILE_SYSTEM_TOOLS
from .database import DATABASE_TOOLS
from .git import GIT_TOOLS
from .communication import COMMUNICATION_TOOLS
from .cloud import CLOUD_TOOLS
from .data import DATA_TOOLS
from .admin import ADMIN_TOOLS

ALL_TOOLS = (
    CORE_TOOLS +
    FILE_SYSTEM_TOOLS +
    DATABASE_TOOLS +
    GIT_TOOLS +
    COMMUNICATION_TOOLS +
    CLOUD_TOOLS +
    DATA_TOOLS +
    ADMIN_TOOLS
)

__all__ = [
    "CORE_TOOLS",
    "FILE_SYSTEM_TOOLS",
    "DATABASE_TOOLS",
    "GIT_TOOLS",
    "COMMUNICATION_TOOLS",
    "CLOUD_TOOLS",
    "DATA_TOOLS",
    "ADMIN_TOOLS",
    "ALL_TOOLS",
]
