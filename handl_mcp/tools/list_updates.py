from handl_mcp.client import get_client
from handl_mcp.formatters import format_comment_line
from handl_mcp.server import mcp


@mcp.tool(name="handl_list_updates")
def handl_list_updates(ticket_id: str) -> str:
    """List updates for a Handl ticket."""
    comments = get_client().get(f"/api/tickets/{ticket_id}/comments") or []
    if not comments:
        return "No updates found."
    return "\n".join(format_comment_line(comment) for comment in comments)
