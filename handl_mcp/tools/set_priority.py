from handl_mcp.client import get_client
from handl_mcp.formatters import format_ticket_details
from handl_mcp.models import TicketPriority
from handl_mcp.server import mcp


@mcp.tool(name="handl_set_priority")
def handl_set_priority(id: str, priority: TicketPriority) -> str:
    """Set the priority of a Handl ticket."""
    ticket = get_client().patch(f"/api/tickets/{id}", json={"priority": priority})
    return f"Ticket priority updated.\n\n{format_ticket_details(ticket)}"
