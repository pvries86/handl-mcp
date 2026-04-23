from handl_mcp.client import get_client
from handl_mcp.formatters import format_requester_line
from handl_mcp.server import mcp


@mcp.tool(name="handl_list_requesters")
def handl_list_requesters() -> str:
    """List saved Handl requesters."""
    requesters = get_client().get("/api/requesters") or []
    if not requesters:
        return "No requesters found."
    return "\n".join(format_requester_line(requester) for requester in requesters)
