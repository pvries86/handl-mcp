from handl_mcp.client import get_client
from handl_mcp.server import mcp


@mcp.tool(name="handl_delete_api_token")
def handl_delete_api_token(id: str) -> str:
    """Revoke a Handl API token."""
    get_client().delete(f"/api/api-tokens/{id}")
    return f"API token {id} deleted."
