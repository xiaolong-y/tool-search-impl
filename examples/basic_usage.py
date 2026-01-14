#!/usr/bin/env python3
"""
Basic Usage Example - Tool Search Implementation

This example demonstrates:
1. Setting up the tool search manager
2. Registering tools from multiple domains
3. Searching for tools
4. Handling search tool calls from Claude
5. Getting tools for API requests
"""

import json
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src import (
    AccessLevel,
    Domain,
    SearchMode,
    ToolSearchManager,
    UserContext,
)
from src.tools import ALL_TOOLS


def main():
    # =================================================================
    # 1. Initialize the Tool Search Manager
    # =================================================================
    print("=" * 60)
    print("Tool Search Implementation - Basic Usage")
    print("=" * 60)

    manager = ToolSearchManager(default_search_mode=SearchMode.HYBRID)

    # Register all predefined tools
    manager.register_tools(ALL_TOOLS)

    print(f"\nRegistered {manager.catalog.size} tools")
    print("\nCatalog Statistics:")
    print(json.dumps(manager.get_stats(), indent=2))

    # =================================================================
    # 2. Create User Contexts
    # =================================================================
    print("\n" + "=" * 60)
    print("User Contexts")
    print("=" * 60)

    # Regular user - limited access
    regular_user = UserContext(
        user_id="user_123",
        access_level=AccessLevel.AUTHENTICATED,
    )

    # Admin user - full access
    admin_user = UserContext(
        user_id="admin_456",
        access_level=AccessLevel.ADMIN,
    )

    # Restricted user - only certain domains
    restricted_user = UserContext(
        user_id="user_789",
        access_level=AccessLevel.AUTHENTICATED,
        allowed_domains=[Domain.FILE_SYSTEM, Domain.GIT],
    )

    # =================================================================
    # 3. Search Examples
    # =================================================================
    print("\n" + "=" * 60)
    print("Search Examples")
    print("=" * 60)

    # Search for file-related tools
    print("\n--- Search: 'read file content' (regular user) ---")
    results = manager.search("read file content", regular_user)
    for r in results:
        print(f"  {r.tool_name}: {r.score:.2f} ({r.match_reason})")

    # Search for database tools
    print("\n--- Search: 'query database sql' (regular user) ---")
    results = manager.search("query database sql", regular_user)
    for r in results:
        print(f"  {r.tool_name}: {r.score:.2f} ({r.match_reason})")

    # Search for admin tools (regular user - should be filtered)
    print("\n--- Search: 'delete user' (regular user) ---")
    results = manager.search("delete user", regular_user)
    for r in results:
        print(f"  {r.tool_name}: {r.score:.2f} ({r.match_reason})")
    if not results:
        print("  (No results - admin tools hidden from regular user)")

    # Same search with admin user
    print("\n--- Search: 'delete user' (admin user) ---")
    results = manager.search("delete user", admin_user)
    for r in results:
        print(f"  {r.tool_name}: {r.score:.2f} ({r.match_reason})")

    # Domain-filtered search
    print("\n--- Search: 'list' filtered to GIT domain ---")
    results = manager.search("list", regular_user, domain_filter=Domain.GIT)
    for r in results:
        print(f"  {r.tool_name}: {r.score:.2f} ({r.match_reason})")

    # Restricted user search
    print("\n--- Search: 'send message' (restricted user - only file/git) ---")
    results = manager.search("send message", restricted_user)
    for r in results:
        print(f"  {r.tool_name}: {r.score:.2f} ({r.match_reason})")
    if not results:
        print("  (No results - communication tools not in allowed domains)")

    # =================================================================
    # 4. Different Search Modes
    # =================================================================
    print("\n" + "=" * 60)
    print("Search Mode Comparison")
    print("=" * 60)

    query = "weather forecast"

    for mode in SearchMode:
        results = manager.search(query, regular_user, mode=mode, limit=3)
        print(f"\n--- {mode.value.upper()} search for '{query}' ---")
        for r in results:
            print(f"  {r.tool_name}: {r.score:.2f}")

    # =================================================================
    # 5. Handle Search Tool Calls
    # =================================================================
    print("\n" + "=" * 60)
    print("Handling Search Tool Calls from Claude")
    print("=" * 60)

    # Simulate a search_tools call from Claude
    tool_call = {
        "query": "send slack message notification",
        "domain": None  # No domain filter
    }

    response = manager.handle_search_tool_call(
        tool_input=tool_call,
        tool_use_id="toolu_123abc",
        user_context=regular_user
    )

    print("\nTool call input:")
    print(json.dumps(tool_call, indent=2))
    print("\nTool result (for Claude):")
    print(json.dumps(response, indent=2))

    # =================================================================
    # 6. Get Tools for API Request
    # =================================================================
    print("\n" + "=" * 60)
    print("Tools for Claude API")
    print("=" * 60)

    api_tools = manager.get_tools_for_api(regular_user)

    print(f"\nTotal tools for API: {len(api_tools)}")

    # Count by defer_loading status
    core = sum(1 for t in api_tools if not t.get("defer_loading", False))
    deferred = sum(1 for t in api_tools if t.get("defer_loading", False))

    print(f"  Core (always loaded): {core}")
    print(f"  Deferred (loaded on search): {deferred}")

    print("\nCore tools (first 5):")
    for tool in api_tools[:5]:
        defer = "deferred" if tool.get("defer_loading") else "core"
        print(f"  - {tool['name']} ({defer})")

    # =================================================================
    # 7. Token Savings Estimate
    # =================================================================
    print("\n" + "=" * 60)
    print("Token Savings Estimate")
    print("=" * 60)

    # Rough estimate: ~100-200 tokens per tool definition
    tokens_per_tool = 150
    total_tools = len(api_tools) - 1  # Exclude search tool
    deferred_tools = deferred

    without_search = total_tools * tokens_per_tool
    with_search = (core * tokens_per_tool) + 500  # 500 tokens for search tool

    print(f"\nWithout tool search: ~{without_search:,} tokens per request")
    print(f"With tool search: ~{with_search:,} tokens per request")
    print(f"Savings: ~{without_search - with_search:,} tokens ({((without_search - with_search) / without_search * 100):.0f}%)")


if __name__ == "__main__":
    main()
