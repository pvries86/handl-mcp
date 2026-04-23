from handl_mcp.client import get_client
from handl_mcp.formatters import format_user_line
from handl_mcp.server import mcp


@mcp.tool(name="handl_me")
def handl_me() -> str:
    """Get the current authenticated Handl user."""
    user = (get_client().get("/api/auth/me") or {}).get("user")
    if not user:
        return "No authenticated user."
    return format_user_line(user)
