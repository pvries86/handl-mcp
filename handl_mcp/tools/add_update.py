from handl_mcp.client import get_client
from handl_mcp.formatters import format_comment_line
from handl_mcp.models import AttachmentInput, CommentSourceType, dump_attachments
from handl_mcp.server import mcp


@mcp.tool(name="handl_add_update")
def handl_add_update(
    ticket_id: str,
    content: str,
    is_internal: bool = False,
    attachments: list[AttachmentInput] | None = None,
    source_type: CommentSourceType = "manual",
    source_file_name: str | None = None,
    email_subject: str | None = None,
    email_from: str | None = None,
    email_sent_at: str | None = None,
) -> str:
    """Add an update to a Handl ticket."""
    comment = get_client().post(
        f"/api/tickets/{ticket_id}/comments",
        json={
            "content": content,
            "isInternal": is_internal,
            "attachments": dump_attachments(attachments),
            "sourceType": source_type,
            "sourceFileName": source_file_name,
            "emailSubject": email_subject,
            "emailFrom": email_from,
            "emailSentAt": email_sent_at,
        },
    )
    return f"Update added successfully.\n\n{format_comment_line(comment)}"
