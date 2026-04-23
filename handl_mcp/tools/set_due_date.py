from handl_mcp.client import get_client
from handl_mcp.formatters import format_ticket_details
from handl_mcp.server import mcp


@mcp.tool(name="handl_set_due_date")
def handl_set_due_date(id: str, deadline: str) -> str:
    """Set the due date of a Handl ticket."""
    ticket = get_client().patch(f"/api/tickets/{id}", json={"deadline": deadline})
    return f"Ticket due date updated.\n\n{format_ticket_details(ticket)}"
