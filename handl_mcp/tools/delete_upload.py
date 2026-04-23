from handl_mcp.client import get_client
from handl_mcp.server import mcp


@mcp.tool(name="handl_delete_upload")
def handl_delete_upload(url: str) -> str:
    """Delete an uploaded file that is not linked anywhere yet."""
    get_client().delete("/api/uploads", params={"url": url})
    return f"Upload deleted: {url}"
