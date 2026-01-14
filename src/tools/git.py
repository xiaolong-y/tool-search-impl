"""Git tools - Version control operations."""

from ..catalog import AccessLevel, Domain, ToolDefinition

GIT_TOOLS = [
    ToolDefinition(
        name="git_status",
        description="Get the current git status (modified files, staged changes)",
        input_schema={
            "type": "object",
            "properties": {
                "repo_path": {"type": "string", "default": "."}
            },
            "required": []
        },
        domain=Domain.GIT,
        tags=["git", "status", "changes"],
        keywords=["status", "modified", "staged", "changes"],
    ),
    ToolDefinition(
        name="git_diff",
        description="Show changes between commits, branches, or working tree",
        input_schema={
            "type": "object",
            "properties": {
                "target": {"type": "string", "description": "Commit, branch, or file"},
                "staged": {"type": "boolean", "default": False},
                "repo_path": {"type": "string", "default": "."}
            },
            "required": []
        },
        domain=Domain.GIT,
        tags=["git", "diff", "changes", "compare"],
        keywords=["diff", "changes", "compare", "delta"],
    ),
    ToolDefinition(
        name="git_log",
        description="Show commit history",
        input_schema={
            "type": "object",
            "properties": {
                "limit": {"type": "integer", "default": 10},
                "branch": {"type": "string"},
                "file": {"type": "string", "description": "Show history for specific file"},
                "repo_path": {"type": "string", "default": "."}
            },
            "required": []
        },
        domain=Domain.GIT,
        tags=["git", "log", "history", "commits"],
        keywords=["log", "history", "commits", "changelog"],
    ),
    ToolDefinition(
        name="git_commit",
        description="Create a new commit with staged changes",
        input_schema={
            "type": "object",
            "properties": {
                "message": {"type": "string", "description": "Commit message"},
                "add_all": {"type": "boolean", "default": False},
                "repo_path": {"type": "string", "default": "."}
            },
            "required": ["message"]
        },
        domain=Domain.GIT,
        tags=["git", "commit", "save"],
        keywords=["commit", "save", "snapshot"],
    ),
    ToolDefinition(
        name="git_push",
        description="Push commits to remote repository",
        input_schema={
            "type": "object",
            "properties": {
                "remote": {"type": "string", "default": "origin"},
                "branch": {"type": "string"},
                "force": {"type": "boolean", "default": False},
                "repo_path": {"type": "string", "default": "."}
            },
            "required": []
        },
        domain=Domain.GIT,
        access_level=AccessLevel.AUTHENTICATED,
        tags=["git", "push", "remote", "upload"],
        keywords=["push", "upload", "sync", "remote"],
    ),
    ToolDefinition(
        name="git_pull",
        description="Pull changes from remote repository",
        input_schema={
            "type": "object",
            "properties": {
                "remote": {"type": "string", "default": "origin"},
                "branch": {"type": "string"},
                "rebase": {"type": "boolean", "default": False},
                "repo_path": {"type": "string", "default": "."}
            },
            "required": []
        },
        domain=Domain.GIT,
        tags=["git", "pull", "fetch", "download"],
        keywords=["pull", "fetch", "download", "sync"],
    ),
    ToolDefinition(
        name="git_branch",
        description="List, create, or delete branches",
        input_schema={
            "type": "object",
            "properties": {
                "action": {"type": "string", "enum": ["list", "create", "delete"]},
                "name": {"type": "string", "description": "Branch name (for create/delete)"},
                "repo_path": {"type": "string", "default": "."}
            },
            "required": ["action"]
        },
        domain=Domain.GIT,
        tags=["git", "branch", "branches"],
        keywords=["branch", "branches", "create", "delete"],
    ),
    ToolDefinition(
        name="git_checkout",
        description="Switch branches or restore files",
        input_schema={
            "type": "object",
            "properties": {
                "target": {"type": "string", "description": "Branch, commit, or file"},
                "create": {"type": "boolean", "default": False, "description": "Create new branch"},
                "repo_path": {"type": "string", "default": "."}
            },
            "required": ["target"]
        },
        domain=Domain.GIT,
        tags=["git", "checkout", "switch"],
        keywords=["checkout", "switch", "restore"],
    ),
    ToolDefinition(
        name="git_merge",
        description="Merge branches together",
        input_schema={
            "type": "object",
            "properties": {
                "branch": {"type": "string", "description": "Branch to merge"},
                "no_ff": {"type": "boolean", "default": False},
                "repo_path": {"type": "string", "default": "."}
            },
            "required": ["branch"]
        },
        domain=Domain.GIT,
        tags=["git", "merge", "combine"],
        keywords=["merge", "combine", "integrate"],
    ),
    ToolDefinition(
        name="git_stash",
        description="Stash or restore uncommitted changes",
        input_schema={
            "type": "object",
            "properties": {
                "action": {"type": "string", "enum": ["push", "pop", "list", "drop"]},
                "message": {"type": "string"},
                "repo_path": {"type": "string", "default": "."}
            },
            "required": ["action"]
        },
        domain=Domain.GIT,
        tags=["git", "stash", "save"],
        keywords=["stash", "save", "temporary"],
    ),
    ToolDefinition(
        name="git_clone",
        description="Clone a repository",
        input_schema={
            "type": "object",
            "properties": {
                "url": {"type": "string"},
                "destination": {"type": "string"},
                "depth": {"type": "integer", "description": "Shallow clone depth"}
            },
            "required": ["url"]
        },
        domain=Domain.GIT,
        tags=["git", "clone", "download"],
        keywords=["clone", "download", "copy"],
    ),
]
