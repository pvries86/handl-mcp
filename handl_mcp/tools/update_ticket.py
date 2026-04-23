from handl_mcp.client import get_client
from handl_mcp.formatters import format_ticket_details
from handl_mcp.models import AttachmentInput, TicketPriority, TicketStatus, dump_attachments
from handl_mcp.server import mcp


@mcp.tool(name="handl_update_ticket")
def handl_update_ticket(
    id: str,
    title: str | None = None,
    description: str | None = None,
    requester_name: str | None = None,
    requester_email: str | None = None,
    status: TicketStatus | None = None,
    priority: TicketPriority | None = None,
    assignee_id: str | None = None,
    assignee_name: str | None = None,
    deadline: str | None = None,
    attachments: list[AttachmentInput] | None = None,
) -> str:
    """Update any editable fields on a Handl ticket."""
    body = {
        "title": title,
        "description": description,
        "requesterName": requester_name,
        "requesterEmail": requester_email,
        "status": status,
        "priority": priority,
        "assigneeId": assignee_id,
        "assigneeName": assignee_name,
        "deadline": deadline,
        "attachments": dump_attachments(attachments) if attachments is not None else None,
    }
    body = {key: value for key, value in body.items() if value is not None}

    if not body:
        raise ValueError("Provide at least one field to update.")

    ticket = get_client().patch(f"/api/tickets/{id}", json=body)
    return f"Ticket updated.\n\n{format_ticket_details(ticket)}"
