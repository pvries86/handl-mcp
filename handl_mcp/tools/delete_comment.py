from handl_mcp.client import get_client
from handl_mcp.server import mcp


@mcp.tool(name="handl_delete_comment")
def handl_delete_comment(ticket_id: str, comment_id: str) -> str:
    """Delete a Handl comment."""
    get_client().delete(f"/api/tickets/{ticket_id}/comments/{comment_id}")
    return f"Comment {comment_id} deleted from ticket {ticket_id}."
