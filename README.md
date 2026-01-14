# Tool Search Implementation

Zero-cost client-side tool discovery for Claude API. Implements [Anthropic's Tool Search Tool](https://docs.anthropic.com/en/docs/build-with-claude/tool-use/tool-search-tool) pattern without server-side costs.

## Features

- **5 Search Strategies**: Keyword, Regex, BM25, Fuzzy, Hybrid
- **Access Control**: PUBLIC → AUTHENTICATED → PRIVILEGED → ADMIN
- **Domain Organization**: 78 tools across 8 domains
- **~89% Token Savings**: Load only what's needed

## Quick Start

```python
from src import ToolSearchManager, UserContext, AccessLevel, SearchMode
from src.tools import ALL_TOOLS

manager = ToolSearchManager(default_search_mode=SearchMode.HYBRID)
manager.register_tools(ALL_TOOLS)

user = UserContext(user_id="user123", access_level=AccessLevel.AUTHENTICATED)

# Search for tools
results = manager.search("send slack message", user)

# Handle Claude's search_tools call
response = manager.handle_search_tool_call(
    tool_input={"query": "database query"},
    tool_use_id="toolu_123",
    user_context=user
)
# Returns: {"type": "tool_result", "content": [{"type": "tool_reference", "tool_name": "sql_query"}, ...]}
```

## Structure

```
src/
├── catalog.py    # ToolDefinition, Domain, AccessLevel
├── search.py     # Search strategies (BM25, Fuzzy, etc.)
├── manager.py    # ToolSearchManager
└── tools/        # 78 example tools (file_system, database, git, cloud, etc.)
```

## Run Example

```bash
python examples/basic_usage.py
```

## License

MIT
