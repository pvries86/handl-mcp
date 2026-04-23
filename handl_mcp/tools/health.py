from handl_mcp.client import get_client
from handl_mcp.server import mcp


@mcp.tool(name="handl_health")
def handl_health() -> str:
    """Check whether the Handl API is healthy."""
    data = get_client().get("/api/health")
    return f"Health OK: {data.get('ok') is True}"
