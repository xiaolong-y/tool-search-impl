"""Communication tools - Slack, email, calendar, etc."""

from ..catalog import AccessLevel, Domain, ToolDefinition

COMMUNICATION_TOOLS = [
    # Slack tools
    ToolDefinition(
        name="slack_send_message",
        description="Send a message to a Slack channel or user",
        input_schema={
            "type": "object",
            "properties": {
                "channel": {"type": "string", "description": "Channel name or user ID"},
                "message": {"type": "string"},
                "thread_ts": {"type": "string", "description": "Thread timestamp for replies"}
            },
            "required": ["channel", "message"]
        },
        domain=Domain.COMMUNICATION,
        access_level=AccessLevel.AUTHENTICATED,
        tags=["slack", "message", "send", "chat"],
        keywords=["slack", "message", "send", "chat", "dm"],
    ),
    ToolDefinition(
        name="slack_read_messages",
        description="Read messages from a Slack channel",
        input_schema={
            "type": "object",
            "properties": {
                "channel": {"type": "string"},
                "limit": {"type": "integer", "default": 50},
                "oldest": {"type": "string", "description": "Start timestamp"}
            },
            "required": ["channel"]
        },
        domain=Domain.COMMUNICATION,
        access_level=AccessLevel.AUTHENTICATED,
        tags=["slack", "read", "messages", "history"],
        keywords=["slack", "read", "history", "fetch"],
    ),
    ToolDefinition(
        name="slack_list_channels",
        description="List Slack channels in the workspace",
        input_schema={
            "type": "object",
            "properties": {
                "types": {"type": "string", "default": "public_channel,private_channel"}
            },
            "required": []
        },
        domain=Domain.COMMUNICATION,
        access_level=AccessLevel.AUTHENTICATED,
        tags=["slack", "channels", "list"],
        keywords=["slack", "channels", "list", "workspace"],
    ),
    ToolDefinition(
        name="slack_search",
        description="Search Slack messages",
        input_schema={
            "type": "object",
            "properties": {
                "query": {"type": "string"},
                "sort": {"type": "string", "enum": ["score", "timestamp"]},
                "count": {"type": "integer", "default": 20}
            },
            "required": ["query"]
        },
        domain=Domain.COMMUNICATION,
        access_level=AccessLevel.AUTHENTICATED,
        tags=["slack", "search", "find"],
        keywords=["slack", "search", "find", "query"],
    ),
    # Email tools
    ToolDefinition(
        name="email_send",
        description="Send an email",
        input_schema={
            "type": "object",
            "properties": {
                "to": {"type": "array", "items": {"type": "string"}},
                "subject": {"type": "string"},
                "body": {"type": "string"},
                "cc": {"type": "array", "items": {"type": "string"}},
                "attachments": {"type": "array", "items": {"type": "string"}}
            },
            "required": ["to", "subject", "body"]
        },
        domain=Domain.COMMUNICATION,
        access_level=AccessLevel.AUTHENTICATED,
        tags=["email", "send", "mail"],
        keywords=["email", "mail", "send", "gmail", "outlook"],
    ),
    ToolDefinition(
        name="email_read",
        description="Read emails from inbox",
        input_schema={
            "type": "object",
            "properties": {
                "folder": {"type": "string", "default": "INBOX"},
                "query": {"type": "string", "description": "Search query"},
                "limit": {"type": "integer", "default": 20},
                "unread_only": {"type": "boolean", "default": False}
            },
            "required": []
        },
        domain=Domain.COMMUNICATION,
        access_level=AccessLevel.AUTHENTICATED,
        tags=["email", "read", "inbox"],
        keywords=["email", "mail", "read", "inbox", "fetch"],
    ),
    ToolDefinition(
        name="email_search",
        description="Search emails",
        input_schema={
            "type": "object",
            "properties": {
                "query": {"type": "string"},
                "folder": {"type": "string"},
                "limit": {"type": "integer", "default": 50}
            },
            "required": ["query"]
        },
        domain=Domain.COMMUNICATION,
        access_level=AccessLevel.AUTHENTICATED,
        tags=["email", "search"],
        keywords=["email", "search", "find", "query"],
    ),
    # Calendar tools
    ToolDefinition(
        name="calendar_list_events",
        description="List calendar events",
        input_schema={
            "type": "object",
            "properties": {
                "start_date": {"type": "string", "format": "date"},
                "end_date": {"type": "string", "format": "date"},
                "calendar_id": {"type": "string", "default": "primary"}
            },
            "required": []
        },
        domain=Domain.COMMUNICATION,
        access_level=AccessLevel.AUTHENTICATED,
        tags=["calendar", "events", "schedule"],
        keywords=["calendar", "events", "schedule", "meetings"],
    ),
    ToolDefinition(
        name="calendar_create_event",
        description="Create a calendar event",
        input_schema={
            "type": "object",
            "properties": {
                "title": {"type": "string"},
                "start": {"type": "string", "format": "date-time"},
                "end": {"type": "string", "format": "date-time"},
                "attendees": {"type": "array", "items": {"type": "string"}},
                "description": {"type": "string"},
                "location": {"type": "string"}
            },
            "required": ["title", "start", "end"]
        },
        domain=Domain.COMMUNICATION,
        access_level=AccessLevel.AUTHENTICATED,
        tags=["calendar", "create", "event", "meeting"],
        keywords=["calendar", "create", "schedule", "meeting", "invite"],
    ),
    ToolDefinition(
        name="calendar_find_free_time",
        description="Find free time slots across calendars",
        input_schema={
            "type": "object",
            "properties": {
                "attendees": {"type": "array", "items": {"type": "string"}},
                "duration_minutes": {"type": "integer"},
                "start_date": {"type": "string", "format": "date"},
                "end_date": {"type": "string", "format": "date"}
            },
            "required": ["attendees", "duration_minutes"]
        },
        domain=Domain.COMMUNICATION,
        access_level=AccessLevel.AUTHENTICATED,
        tags=["calendar", "free", "availability"],
        keywords=["free", "available", "schedule", "find time"],
    ),
]
