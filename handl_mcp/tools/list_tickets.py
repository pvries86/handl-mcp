from handl_mcp.client import get_client
from handl_mcp.formatters import format_ticket_line
from handl_mcp.models import TicketFilter
from handl_mcp.server import mcp


@mcp.tool(name="handl_list_tickets")
def handl_list_tickets(
    filter: TicketFilter = "all",
    current_user_id: str | None = None,
    current_user_email: str | None = None,
) -> str:
    """List Handl tickets without a search term."""
    tickets = get_client().get(
        "/api/tickets",
        params={
            "filter": filter,
            "currentUserId": current_user_id,
            "currentUserEmail": current_user_email,
        },
    ) or []
    if not tickets:
        return "No tickets found."
    return "\n".join(format_ticket_line(ticket) for ticket in tickets[:20])
