from handl_mcp.client import get_client
from handl_mcp.formatters import format_comment_line, format_ticket_details
from handl_mcp.server import mcp


@mcp.tool(name="handl_get_ticket")
def handl_get_ticket(id: str) -> str:
    """Get one Handl ticket together with its updates."""
    # This endpoint returns both the ticket and its comments in one response.
    data = get_client().get(f"/api/tickets/{id}")
    ticket = (data or {}).get("ticket") or data or {}
    comments = (data or {}).get("comments") or []

    sections = [format_ticket_details(ticket)]
    if comments:
        sections.append("Updates:\n" + "\n".join(format_comment_line(comment) for comment in comments))

    return "\n\n".join(sections)
