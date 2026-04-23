from handl_mcp.client import get_client
from handl_mcp.formatters import format_ticket_details
from handl_mcp.models import AttachmentInput, TicketPriority, dump_attachments
from handl_mcp.server import mcp


@mcp.tool(name="handl_create_ticket")
def handl_create_ticket(
    title: str,
    requester_name: str,
    description: str = "",
    priority: TicketPriority = "medium",
    requester_email: str = "",
    attachments: list[AttachmentInput] | None = None,
    tags: list[str] | None = None,
) -> str:
    """Create a helpdesk ticket in Handl."""
    # FastMCP turns the function arguments into the MCP tool schema for us.
    ticket = get_client().post(
        "/api/tickets",
        json={
            "title": title,
            "description": description,
            "priority": priority,
            "requesterName": requester_name,
            "requesterEmail": requester_email,
            "attachments": dump_attachments(attachments),
            "tags": tags or [],
        },
    )
    return f"Ticket created successfully.\n\n{format_ticket_details(ticket)}"
