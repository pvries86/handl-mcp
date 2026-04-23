from handl_mcp.client import get_client
from handl_mcp.formatters import format_user_line
from handl_mcp.models import UserRole
from handl_mcp.server import mcp


@mcp.tool(name="handl_create_user")
def handl_create_user(email: str, display_name: str | None = None, role: UserRole | None = None) -> str:
    """Create a Handl user."""
    user = get_client().post(
        "/api/users",
        json={
            "email": email,
            "displayName": display_name,
            "role": role,
        },
    )
    return f"User created.\n\n{format_user_line(user)}"
