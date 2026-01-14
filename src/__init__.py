"""
Tool Search Implementation - Zero-cost client-side tool discovery.

This package provides a complete implementation for managing large tool
catalogs with efficient client-side search, eliminating the need for
Anthropic's server-side tool search (which may incur additional costs).

Usage:
    from tool_search import ToolSearchManager, UserContext, AccessLevel
    from tool_search.tools import ALL_TOOLS

    # Initialize manager with all tools
    manager = ToolSearchManager()
    manager.register_tools(ALL_TOOLS)

    # Create user context
    user = UserContext(user_id="user123", access_level=AccessLevel.AUTHENTICATED)

    # Search for tools
    results = manager.search("send slack message", user)

    # Get tools for Claude API
    api_tools = manager.get_tools_for_api(user)
"""

from .catalog import AccessLevel, Domain, ToolCatalog, ToolDefinition
from .manager import SearchMode, ToolSearchManager, UserContext
from .search import (
    BM25Search,
    FuzzySearch,
    HybridSearch,
    KeywordSearch,
    RegexSearch,
    SearchResult,
    SearchStrategy,
)

__version__ = "1.0.0"

__all__ = [
    # Catalog
    "ToolCatalog",
    "ToolDefinition",
    "Domain",
    "AccessLevel",
    # Manager
    "ToolSearchManager",
    "UserContext",
    "SearchMode",
    # Search
    "SearchStrategy",
    "SearchResult",
    "KeywordSearch",
    "RegexSearch",
    "BM25Search",
    "FuzzySearch",
    "HybridSearch",
]
