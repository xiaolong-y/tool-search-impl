"""Database tools - SQL and data operations."""

from ..catalog import AccessLevel, Domain, ToolDefinition

DATABASE_TOOLS = [
    ToolDefinition(
        name="sql_query",
        description="Execute a SELECT SQL query and return results",
        input_schema={
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "SQL SELECT query"},
                "database": {"type": "string", "description": "Database name or connection"},
                "limit": {"type": "integer", "default": 100}
            },
            "required": ["query"]
        },
        domain=Domain.DATABASE,
        tags=["sql", "query", "select", "read"],
        keywords=["select", "query", "fetch", "get"],
    ),
    ToolDefinition(
        name="sql_execute",
        description="Execute a SQL statement (INSERT, UPDATE, DELETE)",
        input_schema={
            "type": "object",
            "properties": {
                "statement": {"type": "string", "description": "SQL statement"},
                "database": {"type": "string"},
                "params": {"type": "array", "description": "Query parameters"}
            },
            "required": ["statement"]
        },
        domain=Domain.DATABASE,
        access_level=AccessLevel.PRIVILEGED,
        tags=["sql", "execute", "write", "modify"],
        keywords=["insert", "update", "delete", "execute"],
    ),
    ToolDefinition(
        name="list_tables",
        description="List all tables in a database",
        input_schema={
            "type": "object",
            "properties": {
                "database": {"type": "string"},
                "schema": {"type": "string", "default": "public"}
            },
            "required": []
        },
        domain=Domain.DATABASE,
        tags=["tables", "list", "schema"],
        keywords=["tables", "show", "list", "schema"],
    ),
    ToolDefinition(
        name="describe_table",
        description="Get the schema/structure of a database table",
        input_schema={
            "type": "object",
            "properties": {
                "table": {"type": "string"},
                "database": {"type": "string"}
            },
            "required": ["table"]
        },
        domain=Domain.DATABASE,
        tags=["schema", "describe", "columns", "structure"],
        keywords=["describe", "columns", "schema", "structure"],
    ),
    ToolDefinition(
        name="create_table",
        description="Create a new database table",
        input_schema={
            "type": "object",
            "properties": {
                "table": {"type": "string"},
                "columns": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "name": {"type": "string"},
                            "type": {"type": "string"},
                            "nullable": {"type": "boolean"},
                            "primary_key": {"type": "boolean"}
                        }
                    }
                },
                "database": {"type": "string"}
            },
            "required": ["table", "columns"]
        },
        domain=Domain.DATABASE,
        access_level=AccessLevel.ADMIN,
        tags=["create", "table", "ddl"],
        keywords=["create", "table", "ddl"],
    ),
    ToolDefinition(
        name="drop_table",
        description="Drop/delete a database table (DANGEROUS)",
        input_schema={
            "type": "object",
            "properties": {
                "table": {"type": "string"},
                "database": {"type": "string"},
                "cascade": {"type": "boolean", "default": False}
            },
            "required": ["table"]
        },
        domain=Domain.DATABASE,
        access_level=AccessLevel.ADMIN,
        tags=["drop", "delete", "table", "ddl"],
        keywords=["drop", "delete", "remove", "table"],
    ),
    ToolDefinition(
        name="backup_database",
        description="Create a backup of the database",
        input_schema={
            "type": "object",
            "properties": {
                "database": {"type": "string"},
                "output_path": {"type": "string"},
                "format": {"type": "string", "enum": ["sql", "binary"], "default": "sql"}
            },
            "required": ["database", "output_path"]
        },
        domain=Domain.DATABASE,
        access_level=AccessLevel.ADMIN,
        tags=["backup", "dump", "export"],
        keywords=["backup", "dump", "export", "pg_dump"],
    ),
    ToolDefinition(
        name="run_migration",
        description="Run database migrations",
        input_schema={
            "type": "object",
            "properties": {
                "direction": {"type": "string", "enum": ["up", "down"]},
                "steps": {"type": "integer", "default": 1},
                "database": {"type": "string"}
            },
            "required": ["direction"]
        },
        domain=Domain.DATABASE,
        access_level=AccessLevel.ADMIN,
        tags=["migration", "schema", "upgrade"],
        keywords=["migrate", "migration", "upgrade", "alembic"],
    ),
    ToolDefinition(
        name="analyze_query",
        description="Analyze a SQL query's execution plan",
        input_schema={
            "type": "object",
            "properties": {
                "query": {"type": "string"},
                "database": {"type": "string"}
            },
            "required": ["query"]
        },
        domain=Domain.DATABASE,
        tags=["explain", "analyze", "performance", "plan"],
        keywords=["explain", "analyze", "plan", "performance"],
    ),
]
