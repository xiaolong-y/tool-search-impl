"""File system tools - File and directory operations."""

from ..catalog import AccessLevel, Domain, ToolDefinition

FILE_SYSTEM_TOOLS = [
    ToolDefinition(
        name="read_file",
        description="Read the contents of a file at the specified path",
        input_schema={
            "type": "object",
            "properties": {
                "path": {"type": "string", "description": "File path to read"},
                "encoding": {"type": "string", "default": "utf-8"}
            },
            "required": ["path"]
        },
        domain=Domain.FILE_SYSTEM,
        tags=["file", "read", "content"],
        keywords=["cat", "open", "load", "view"],
    ),
    ToolDefinition(
        name="write_file",
        description="Write content to a file, creating it if it doesn't exist",
        input_schema={
            "type": "object",
            "properties": {
                "path": {"type": "string", "description": "File path to write"},
                "content": {"type": "string", "description": "Content to write"},
                "mode": {"type": "string", "enum": ["overwrite", "append"], "default": "overwrite"}
            },
            "required": ["path", "content"]
        },
        domain=Domain.FILE_SYSTEM,
        tags=["file", "write", "create", "save"],
        keywords=["save", "create", "output"],
    ),
    ToolDefinition(
        name="list_directory",
        description="List files and subdirectories in a directory",
        input_schema={
            "type": "object",
            "properties": {
                "path": {"type": "string", "description": "Directory path"},
                "recursive": {"type": "boolean", "default": False},
                "pattern": {"type": "string", "description": "Glob pattern to filter"}
            },
            "required": ["path"]
        },
        domain=Domain.FILE_SYSTEM,
        tags=["directory", "list", "files"],
        keywords=["ls", "dir", "find", "glob"],
    ),
    ToolDefinition(
        name="search_files",
        description="Search for files matching a pattern or containing text",
        input_schema={
            "type": "object",
            "properties": {
                "directory": {"type": "string", "description": "Root directory to search"},
                "pattern": {"type": "string", "description": "Filename pattern (glob)"},
                "content_pattern": {"type": "string", "description": "Regex to match in file contents"},
                "max_results": {"type": "integer", "default": 100}
            },
            "required": ["directory"]
        },
        domain=Domain.FILE_SYSTEM,
        tags=["search", "find", "grep"],
        keywords=["find", "grep", "locate", "search"],
    ),
    ToolDefinition(
        name="copy_file",
        description="Copy a file from source to destination",
        input_schema={
            "type": "object",
            "properties": {
                "source": {"type": "string"},
                "destination": {"type": "string"},
                "overwrite": {"type": "boolean", "default": False}
            },
            "required": ["source", "destination"]
        },
        domain=Domain.FILE_SYSTEM,
        tags=["file", "copy", "duplicate"],
        keywords=["cp", "copy", "duplicate"],
    ),
    ToolDefinition(
        name="move_file",
        description="Move or rename a file",
        input_schema={
            "type": "object",
            "properties": {
                "source": {"type": "string"},
                "destination": {"type": "string"}
            },
            "required": ["source", "destination"]
        },
        domain=Domain.FILE_SYSTEM,
        tags=["file", "move", "rename"],
        keywords=["mv", "move", "rename"],
    ),
    ToolDefinition(
        name="delete_file",
        description="Delete a file (use with caution)",
        input_schema={
            "type": "object",
            "properties": {
                "path": {"type": "string"},
                "force": {"type": "boolean", "default": False}
            },
            "required": ["path"]
        },
        domain=Domain.FILE_SYSTEM,
        access_level=AccessLevel.PRIVILEGED,
        tags=["file", "delete", "remove"],
        keywords=["rm", "delete", "remove", "unlink"],
    ),
    ToolDefinition(
        name="get_file_info",
        description="Get metadata about a file (size, modified time, permissions)",
        input_schema={
            "type": "object",
            "properties": {
                "path": {"type": "string"}
            },
            "required": ["path"]
        },
        domain=Domain.FILE_SYSTEM,
        tags=["file", "info", "metadata", "stat"],
        keywords=["stat", "info", "metadata", "size"],
    ),
    ToolDefinition(
        name="create_directory",
        description="Create a new directory",
        input_schema={
            "type": "object",
            "properties": {
                "path": {"type": "string"},
                "parents": {"type": "boolean", "default": True, "description": "Create parent dirs"}
            },
            "required": ["path"]
        },
        domain=Domain.FILE_SYSTEM,
        tags=["directory", "create", "mkdir"],
        keywords=["mkdir", "create", "folder"],
    ),
    ToolDefinition(
        name="watch_file",
        description="Watch a file or directory for changes",
        input_schema={
            "type": "object",
            "properties": {
                "path": {"type": "string"},
                "events": {
                    "type": "array",
                    "items": {"type": "string", "enum": ["create", "modify", "delete"]},
                    "default": ["modify"]
                }
            },
            "required": ["path"]
        },
        domain=Domain.FILE_SYSTEM,
        tags=["watch", "monitor", "events"],
        keywords=["watch", "monitor", "notify", "inotify"],
    ),
]
