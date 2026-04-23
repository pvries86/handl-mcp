from handl_mcp.client import get_client
from handl_mcp.formatters import format_comment_line
from handl_mcp.server import mcp


@mcp.tool(name="handl_update_comment")
def handl_update_comment(
    ticket_id: str,
    comment_id: str,
    content: str | None = None,
    is_internal: bool | None = None,
) -> str:
    """Update an existing Handl comment."""
    body = {
        "content": content,
        "isInternal": is_internal,
    }
    body = {key: value for key, value in body.items() if value is not None}

    if not body:
        raise ValueError("Provide content or is_internal.")

    comment = get_client().patch(f"/api/tickets/{ticket_id}/comments/{comment_id}", json=body)
    return f"Update changed successfully.\n\n{format_comment_line(comment)}"
