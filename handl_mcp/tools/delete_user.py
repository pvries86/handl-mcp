from handl_mcp.client import get_client
from handl_mcp.server import mcp


@mcp.tool(name="handl_delete_user")
def handl_delete_user(id: str) -> str:
    """Delete a Handl user."""
    get_client().delete(f"/api/users/{id}")
    return f"User {id} deleted."
