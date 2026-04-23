from handl_mcp.client import get_client
from handl_mcp.formatters import format_ticket_details
from handl_mcp.models import TicketStatus
from handl_mcp.server import mcp


@mcp.tool(name="handl_set_status")
def handl_set_status(id: str, status: TicketStatus) -> str:
    """Set the status of a Handl ticket."""
    ticket = get_client().patch(f"/api/tickets/{id}", json={"status": status})
    return f"Ticket status updated.\n\n{format_ticket_details(ticket)}"
