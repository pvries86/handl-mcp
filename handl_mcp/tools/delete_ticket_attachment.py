from handl_mcp.client import get_client
from handl_mcp.formatters import format_ticket_details
from handl_mcp.server import mcp


@mcp.tool(name="handl_delete_ticket_attachment")
def handl_delete_ticket_attachment(ticket_id: str, url: str) -> str:
    """Delete an attachment from a Handl ticket."""
    ticket = get_client().delete(f"/api/tickets/{ticket_id}/attachments", params={"url": url})
    return f"Ticket attachment deleted.\n\n{format_ticket_details(ticket or {})}"
