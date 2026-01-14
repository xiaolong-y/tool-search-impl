"""
Tool Search Manager - Main orchestrator for tool search.

Handles:
- Tool registration and organization
- Search across all registered tools
- Access control and filtering
- API response formatting
"""

from dataclasses import dataclass
from enum import Enum
from typing import Any, Dict, List, Optional, Set

from .catalog import AccessLevel, Domain, ToolCatalog, ToolDefinition
from .search import (
    BM25Search,
    FuzzySearch,
    HybridSearch,
    KeywordSearch,
    RegexSearch,
    SearchResult,
    SearchStrategy,
)


class SearchMode(Enum):
    """Available search modes."""
    KEYWORD = "keyword"
    REGEX = "regex"
    BM25 = "bm25"
    FUZZY = "fuzzy"
    HYBRID = "hybrid"


@dataclass
class UserContext:
    """User context for access control and personalization."""
    user_id: str
    access_level: AccessLevel = AccessLevel.PUBLIC
    allowed_domains: Optional[List[Domain]] = None  # None = all domains
    tenant_id: Optional[str] = None  # For multi-tenant scenarios


class ToolSearchManager:
    """
    Main class for managing tool search.

    Usage:
        manager = ToolSearchManager()
        manager.register_domain_tools(Domain.DATABASE, db_tools)
        manager.register_domain_tools(Domain.GIT, git_tools)

        # Handle search requests
        results = manager.search("query database", user_context)

        # Get tools for API
        api_tools = manager.get_tools_for_api(user_context)
    """

    # Custom search tool definition (always included, never deferred)
    SEARCH_TOOL = {
        "name": "search_tools",
        "description": (
            "Search for available tools by keyword or description. "
            "Use this to discover tools that can help with the current task. "
            "Returns tool names that match your query."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "Search query - keywords or natural language describing what you need"
                },
                "domain": {
                    "type": "string",
                    "description": "Optional: filter by domain (file_system, database, git, communication, etc.)",
                    "enum": [d.value for d in Domain]
                }
            },
            "required": ["query"]
        }
    }

    def __init__(self, default_search_mode: SearchMode = SearchMode.HYBRID):
        self.catalog = ToolCatalog()
        self.default_search_mode = default_search_mode

        # Initialize search strategies
        self._strategies: dict[SearchMode, SearchStrategy] = {
            SearchMode.KEYWORD: KeywordSearch(),
            SearchMode.REGEX: RegexSearch(),
            SearchMode.BM25: BM25Search(),
            SearchMode.FUZZY: FuzzySearch(),
            SearchMode.HYBRID: HybridSearch(),
        }

        # Tenant-specific tool registrations
        self._tenant_tools: dict[str, set[str]] = {}

    def register_tool(self, tool: ToolDefinition) -> None:
        """Register a single tool."""
        self.catalog.register(tool)

    def register_tools(self, tools: list[ToolDefinition]) -> None:
        """Register multiple tools."""
        self.catalog.register_many(tools)

    def register_domain_tools(
        self,
        domain: Domain,
        tools: list[ToolDefinition]
    ) -> None:
        """Register tools under a specific domain."""
        for tool in tools:
            tool.domain = domain
            self.catalog.register(tool)

    def register_tenant_tool(
        self,
        tenant_id: str,
        tool: ToolDefinition
    ) -> None:
        """Register a tool for a specific tenant only."""
        self.catalog.register(tool)
        if tenant_id not in self._tenant_tools:
            self._tenant_tools[tenant_id] = set()
        self._tenant_tools[tenant_id].add(tool.name)

    def search(
        self,
        query: str,
        user_context: Optional[UserContext] = None,
        mode: Optional[SearchMode] = None,
        limit: int = 5,
        domain_filter: Optional[Domain] = None
    ) -> List[SearchResult]:
        """
        Search for tools matching the query.

        Args:
            query: Search query string
            user_context: User context for filtering
            mode: Search mode (defaults to manager's default)
            limit: Maximum results
            domain_filter: Optional domain to filter by

        Returns:
            List of SearchResult with tool names and scores
        """
        mode = mode or self.default_search_mode
        strategy = self._strategies[mode]

        # Get search index
        index = self.catalog.get_searchable_index()

        # Apply filters
        if user_context:
            index = self._filter_index(index, user_context, domain_filter)
        elif domain_filter:
            index = self._filter_by_domain(index, domain_filter)

        return strategy.search(query, index, limit)

    def _filter_index(
        self,
        index: Dict[str, str],
        user_context: UserContext,
        domain_filter: Optional[Domain] = None
    ) -> Dict[str, str]:
        """Filter index based on user context."""
        filtered = {}

        for tool_name, searchable_text in index.items():
            tool = self.catalog.get(tool_name)
            if not tool or not tool.enabled:
                continue

            # Access level check
            if not self._check_access(tool, user_context):
                continue

            # Domain filter
            if domain_filter and tool.domain != domain_filter:
                continue

            # Allowed domains check
            if user_context.allowed_domains is not None:
                if tool.domain not in user_context.allowed_domains:
                    continue

            # Tenant check
            if user_context.tenant_id:
                if tool_name in self._tenant_tools.get(user_context.tenant_id, set()):
                    filtered[tool_name] = searchable_text
                elif tool_name not in self._get_all_tenant_tools():
                    # Tool is not tenant-specific, include it
                    filtered[tool_name] = searchable_text
            else:
                # No tenant, exclude tenant-specific tools
                if tool_name not in self._get_all_tenant_tools():
                    filtered[tool_name] = searchable_text

        return filtered

    def _filter_by_domain(
        self,
        index: Dict[str, str],
        domain: Domain
    ) -> Dict[str, str]:
        """Filter index by domain."""
        return {
            name: text for name, text in index.items()
            if self.catalog.get(name) and self.catalog.get(name).domain == domain
        }

    def _check_access(
        self,
        tool: ToolDefinition,
        user_context: UserContext
    ) -> bool:
        """Check if user has access to tool."""
        level_order = [
            AccessLevel.PUBLIC,
            AccessLevel.AUTHENTICATED,
            AccessLevel.PRIVILEGED,
            AccessLevel.ADMIN
        ]
        user_idx = level_order.index(user_context.access_level)
        tool_idx = level_order.index(tool.access_level)
        return user_idx >= tool_idx

    def _get_all_tenant_tools(self) -> Set[str]:
        """Get all tenant-specific tool names."""
        all_tenant = set()
        for tools in self._tenant_tools.values():
            all_tenant.update(tools)
        return all_tenant

    def handle_search_tool_call(
        self,
        tool_input: Dict[str, Any],
        tool_use_id: str,
        user_context: Optional[UserContext] = None
    ) -> Dict[str, Any]:
        """
        Handle a search_tools call from Claude.

        Returns a tool_result with tool_reference blocks.
        """
        query = tool_input.get("query", "")
        domain_str = tool_input.get("domain")
        domain_filter = Domain(domain_str) if domain_str else None

        results = self.search(
            query=query,
            user_context=user_context,
            domain_filter=domain_filter
        )

        # Format as tool_reference blocks
        return {
            "type": "tool_result",
            "tool_use_id": tool_use_id,
            "content": [
                {"type": "tool_reference", "tool_name": r.tool_name}
                for r in results
            ]
        }

    def get_tools_for_api(
        self,
        user_context: Optional[UserContext] = None,
        include_search_tool: bool = True
    ) -> List[Dict[str, Any]]:
        """
        Get tools formatted for Claude API.

        Returns:
            List of tool definitions ready for API request
        """
        tools = []

        # Add search tool first (never deferred)
        if include_search_tool:
            tools.append(self.SEARCH_TOOL)

        # Add core tools (not deferred)
        for tool in self.catalog.get_core_tools():
            if user_context and not self._check_access(tool, user_context):
                continue
            tools.append(tool.to_api_format())

        # Add deferred tools
        for tool in self.catalog.get_deferred_tools():
            if user_context and not self._check_access(tool, user_context):
                continue
            tools.append(tool.to_api_format())

        return tools

    def get_stats(self) -> Dict[str, Any]:
        """Get manager statistics."""
        return {
            **self.catalog.stats(),
            "search_mode": self.default_search_mode.value,
            "tenants": list(self._tenant_tools.keys()),
        }
