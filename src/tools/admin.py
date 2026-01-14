"""Admin tools - Privileged/destructive operations."""

from ..catalog import AccessLevel, Domain, ToolDefinition

ADMIN_TOOLS = [
    # System administration
    ToolDefinition(
        name="execute_shell",
        description="Execute a shell command (use with extreme caution)",
        input_schema={
            "type": "object",
            "properties": {
                "command": {"type": "string"},
                "timeout": {"type": "integer", "default": 30},
                "working_dir": {"type": "string"}
            },
            "required": ["command"]
        },
        domain=Domain.ADMIN,
        access_level=AccessLevel.ADMIN,
        tags=["shell", "command", "execute", "bash"],
        keywords=["shell", "bash", "command", "execute", "run"],
    ),
    ToolDefinition(
        name="manage_process",
        description="Start, stop, or restart a system process",
        input_schema={
            "type": "object",
            "properties": {
                "action": {"type": "string", "enum": ["start", "stop", "restart", "status"]},
                "service": {"type": "string"}
            },
            "required": ["action", "service"]
        },
        domain=Domain.ADMIN,
        access_level=AccessLevel.ADMIN,
        tags=["process", "service", "systemd"],
        keywords=["process", "service", "systemctl", "start", "stop"],
    ),
    ToolDefinition(
        name="view_system_logs",
        description="View system logs",
        input_schema={
            "type": "object",
            "properties": {
                "log_file": {"type": "string"},
                "lines": {"type": "integer", "default": 100},
                "filter": {"type": "string"}
            },
            "required": []
        },
        domain=Domain.ADMIN,
        access_level=AccessLevel.PRIVILEGED,
        tags=["logs", "system", "view"],
        keywords=["logs", "syslog", "journalctl", "view"],
    ),
    # User management
    ToolDefinition(
        name="create_user",
        description="Create a new user account",
        input_schema={
            "type": "object",
            "properties": {
                "username": {"type": "string"},
                "email": {"type": "string"},
                "role": {"type": "string"},
                "send_invite": {"type": "boolean", "default": True}
            },
            "required": ["username", "email"]
        },
        domain=Domain.ADMIN,
        access_level=AccessLevel.ADMIN,
        tags=["user", "create", "account"],
        keywords=["user", "create", "account", "add"],
    ),
    ToolDefinition(
        name="delete_user",
        description="Delete a user account (PERMANENT)",
        input_schema={
            "type": "object",
            "properties": {
                "username": {"type": "string"},
                "delete_data": {"type": "boolean", "default": False}
            },
            "required": ["username"]
        },
        domain=Domain.ADMIN,
        access_level=AccessLevel.ADMIN,
        tags=["user", "delete", "remove"],
        keywords=["user", "delete", "remove", "account"],
    ),
    ToolDefinition(
        name="modify_permissions",
        description="Modify user or group permissions",
        input_schema={
            "type": "object",
            "properties": {
                "subject": {"type": "string", "description": "User or group"},
                "resource": {"type": "string"},
                "permissions": {"type": "array", "items": {"type": "string"}}
            },
            "required": ["subject", "resource", "permissions"]
        },
        domain=Domain.ADMIN,
        access_level=AccessLevel.ADMIN,
        tags=["permissions", "access", "security"],
        keywords=["permissions", "access", "grant", "revoke", "acl"],
    ),
    # Data management
    ToolDefinition(
        name="purge_data",
        description="Permanently delete data (IRREVERSIBLE)",
        input_schema={
            "type": "object",
            "properties": {
                "resource_type": {"type": "string"},
                "filter": {"type": "object"},
                "confirm": {"type": "boolean", "description": "Must be true to execute"}
            },
            "required": ["resource_type", "confirm"]
        },
        domain=Domain.ADMIN,
        access_level=AccessLevel.ADMIN,
        tags=["purge", "delete", "data", "permanent"],
        keywords=["purge", "delete", "permanent", "remove", "wipe"],
    ),
    ToolDefinition(
        name="export_all_data",
        description="Export all data for a user/organization (GDPR)",
        input_schema={
            "type": "object",
            "properties": {
                "subject_id": {"type": "string"},
                "format": {"type": "string", "enum": ["json", "csv", "archive"]},
                "include_metadata": {"type": "boolean", "default": True}
            },
            "required": ["subject_id"]
        },
        domain=Domain.ADMIN,
        access_level=AccessLevel.ADMIN,
        tags=["export", "gdpr", "data"],
        keywords=["export", "gdpr", "data", "backup", "compliance"],
    ),
    # System configuration
    ToolDefinition(
        name="update_config",
        description="Update system configuration",
        input_schema={
            "type": "object",
            "properties": {
                "config_key": {"type": "string"},
                "value": {"type": "string"},
                "restart_required": {"type": "boolean", "default": False}
            },
            "required": ["config_key", "value"]
        },
        domain=Domain.ADMIN,
        access_level=AccessLevel.ADMIN,
        tags=["config", "settings", "update"],
        keywords=["config", "configuration", "settings", "update"],
    ),
    ToolDefinition(
        name="rotate_secrets",
        description="Rotate API keys, passwords, or certificates",
        input_schema={
            "type": "object",
            "properties": {
                "secret_type": {"type": "string", "enum": ["api_key", "password", "certificate"]},
                "identifier": {"type": "string"}
            },
            "required": ["secret_type", "identifier"]
        },
        domain=Domain.ADMIN,
        access_level=AccessLevel.ADMIN,
        tags=["secrets", "security", "rotate"],
        keywords=["rotate", "secrets", "api key", "password", "certificate"],
    ),
    # Audit
    ToolDefinition(
        name="audit_log",
        description="View audit logs for security events",
        input_schema={
            "type": "object",
            "properties": {
                "start_date": {"type": "string", "format": "date"},
                "end_date": {"type": "string", "format": "date"},
                "event_type": {"type": "string"},
                "user": {"type": "string"}
            },
            "required": []
        },
        domain=Domain.ADMIN,
        access_level=AccessLevel.ADMIN,
        tags=["audit", "security", "logs"],
        keywords=["audit", "security", "logs", "events", "compliance"],
    ),
]
