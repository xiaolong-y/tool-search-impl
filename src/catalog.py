"""
Tool Catalog - Manages tool definitions organized by domain.

Zero-cost client-side tool search implementation.
"""

from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Dict, List, Optional


class Domain(Enum):
    """Tool domains for organization and filtering."""
    CORE = "core"                    # Always loaded, essential tools
    FILE_SYSTEM = "file_system"      # File operations
    DATABASE = "database"            # SQL, queries, migrations
    GIT = "git"                      # Version control
    COMMUNICATION = "communication"  # Slack, email, calendar
    CLOUD = "cloud"                  # AWS, GCP, Azure
    DATA = "data"                    # Analytics, visualization
    SECURITY = "security"            # Auth, encryption, audit
    ADMIN = "admin"                  # Destructive/privileged ops
    CUSTOM = "custom"                # User-defined plugins


class AccessLevel(Enum):
    """Access control levels for tools."""
    PUBLIC = "public"           # Anyone can use
    AUTHENTICATED = "auth"      # Logged in users
    PRIVILEGED = "privileged"   # Elevated permissions
    ADMIN = "admin"             # Admin only


@dataclass
class ToolDefinition:
    """Complete tool definition with metadata."""
    name: str
    description: str
    input_schema: dict[str, Any]
    domain: Domain = Domain.CUSTOM
    access_level: AccessLevel = AccessLevel.PUBLIC
    tags: list[str] = field(default_factory=list)
    defer_loading: bool = True
    enabled: bool = True

    # Search optimization
    keywords: list[str] = field(default_factory=list)

    def to_api_format(self) -> dict[str, Any]:
        """Convert to Claude API tool format."""
        return {
            "name": self.name,
            "description": self.description,
            "input_schema": self.input_schema,
            "defer_loading": self.defer_loading
        }

    def get_searchable_text(self) -> str:
        """Get all searchable text for this tool."""
        parts = [
            self.name,
            self.description,
            " ".join(self.tags),
            " ".join(self.keywords),
            self.domain.value
        ]
        # Include parameter names and descriptions
        if props := self.input_schema.get("properties", {}):
            for param_name, param_def in props.items():
                parts.append(param_name)
                if desc := param_def.get("description"):
                    parts.append(desc)
        return " ".join(parts).lower()


class ToolCatalog:
    """
    Manages a collection of tools organized by domain.

    Supports:
    - Domain-based organization
    - Access control filtering
    - Efficient search indexing
    - Dynamic tool registration
    """

    def __init__(self):
        self._tools: dict[str, ToolDefinition] = {}
        self._by_domain: dict[Domain, list[str]] = {d: [] for d in Domain}
        self._search_index: dict[str, str] = {}  # tool_name -> searchable_text

    def register(self, tool: ToolDefinition) -> None:
        """Register a tool in the catalog."""
        self._tools[tool.name] = tool
        self._by_domain[tool.domain].append(tool.name)
        self._search_index[tool.name] = tool.get_searchable_text()

    def register_many(self, tools: list[ToolDefinition]) -> None:
        """Register multiple tools."""
        for tool in tools:
            self.register(tool)

    def get(self, name: str) -> Optional[ToolDefinition]:
        """Get a tool by name."""
        return self._tools.get(name)

    def get_by_domain(self, domain: Domain) -> list[ToolDefinition]:
        """Get all tools in a domain."""
        return [self._tools[name] for name in self._by_domain[domain]]

    def get_core_tools(self) -> list[ToolDefinition]:
        """Get tools that should always be loaded (non-deferred)."""
        return [t for t in self._tools.values() if not t.defer_loading]

    def get_deferred_tools(self) -> list[ToolDefinition]:
        """Get tools that are deferred (loaded on search)."""
        return [t for t in self._tools.values() if t.defer_loading]

    def filter_by_access(
        self,
        tools: list[ToolDefinition],
        user_level: AccessLevel
    ) -> list[ToolDefinition]:
        """Filter tools based on user access level."""
        level_order = [
            AccessLevel.PUBLIC,
            AccessLevel.AUTHENTICATED,
            AccessLevel.PRIVILEGED,
            AccessLevel.ADMIN
        ]
        user_idx = level_order.index(user_level)
        return [
            t for t in tools
            if level_order.index(t.access_level) <= user_idx
        ]

    def get_all_for_api(
        self,
        user_level: AccessLevel = AccessLevel.PUBLIC
    ) -> list[dict[str, Any]]:
        """Get all tools in API format, filtered by access."""
        tools = self.filter_by_access(list(self._tools.values()), user_level)
        return [t.to_api_format() for t in tools if t.enabled]

    def get_searchable_index(self) -> dict[str, str]:
        """Get the search index (tool_name -> searchable_text)."""
        return self._search_index.copy()

    @property
    def size(self) -> int:
        """Number of tools in catalog."""
        return len(self._tools)

    def stats(self) -> dict[str, Any]:
        """Get catalog statistics."""
        return {
            "total_tools": self.size,
            "by_domain": {d.value: len(names) for d, names in self._by_domain.items()},
            "core_tools": len(self.get_core_tools()),
            "deferred_tools": len(self.get_deferred_tools()),
        }
