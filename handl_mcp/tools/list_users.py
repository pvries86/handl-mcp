from handl_mcp.client import get_client
from handl_mcp.formatters import format_user_line
from handl_mcp.server import mcp


@mcp.tool(name="handl_list_users")
def handl_list_users() -> str:
    """List Handl users."""
    users = get_client().get("/api/users") or []
    if not users:
        return "No users found."
    return "\n".join(format_user_line(user) for user in users)
