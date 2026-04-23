from handl_mcp.client import get_client
from handl_mcp.formatters import format_user_line
from handl_mcp.server import mcp


@mcp.tool(name="handl_list_agents")
def handl_list_agents() -> str:
    """List assignable Handl agents and admins."""
    users = get_client().get("/api/users/agents") or []
    if not users:
        return "No agents found."
    return "\n".join(format_user_line(user) for user in users)
