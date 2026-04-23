from handl_mcp.client import get_client
from handl_mcp.formatters import format_user_line
from handl_mcp.models import UserRole
from handl_mcp.server import mcp


@mcp.tool(name="handl_update_user")
def handl_update_user(
    id: str,
    display_name: str | None = None,
    role: UserRole | None = None,
    photo_url: str | None = None,
) -> str:
    """Update a Handl user."""
    body = {
        "displayName": display_name,
        "role": role,
        "photoURL": photo_url,
    }
    body = {key: value for key, value in body.items() if value is not None}

    if not body:
        raise ValueError("Provide at least one field to update.")

    user = get_client().patch(f"/api/users/{id}", json=body)
    return f"User updated.\n\n{format_user_line(user)}"
