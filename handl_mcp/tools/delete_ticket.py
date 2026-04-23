from handl_mcp.client import get_client
from handl_mcp.server import mcp


@mcp.tool(name="handl_delete_ticket")
def handl_delete_ticket(id: str) -> str:
    """Delete a Handl ticket."""
    get_client().delete(f"/api/tickets/{id}")
    return f"Ticket {id} deleted."
