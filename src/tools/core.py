"""Core tools - Always loaded, essential operations."""

from ..catalog import AccessLevel, Domain, ToolDefinition

CORE_TOOLS = [
    ToolDefinition(
        name="help",
        description="Get help and information about available tools and capabilities",
        input_schema={
            "type": "object",
            "properties": {
                "topic": {
                    "type": "string",
                    "description": "Topic to get help on"
                }
            },
            "required": []
        },
        domain=Domain.CORE,
        defer_loading=False,  # Always loaded
        tags=["help", "info", "documentation"],
    ),
    ToolDefinition(
        name="echo",
        description="Echo back the input - useful for testing and debugging",
        input_schema={
            "type": "object",
            "properties": {
                "message": {"type": "string"}
            },
            "required": ["message"]
        },
        domain=Domain.CORE,
        defer_loading=False,
        tags=["test", "debug", "utility"],
    ),
]
