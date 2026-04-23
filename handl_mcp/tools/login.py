from handl_mcp.client import get_client
from handl_mcp.formatters import format_user_line
from handl_mcp.server import mcp


@mcp.tool(name="handl_login")
def handl_login(email: str, display_name: str | None = None) -> str:
    """Sign in with a provisioned Handl account."""
    data = get_client().post(
        "/api/auth/login",
        json={
            "email": email,
            "displayName": display_name,
        },
    )
    return "\n".join(
        [
            f"Token: {data.get('token', '')}",
            f"User: {format_user_line(data.get('user') or {})}",
        ]
    )
