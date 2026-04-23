from pathlib import Path

from handl_mcp.client import get_client
from handl_mcp.formatters import format_attachment_line
from handl_mcp.server import mcp


@mcp.tool(name="handl_upload_file")
def handl_upload_file(file_path: Path) -> str:
    """Upload a file to Handl."""
    attachment = get_client().upload("/api/uploads", file_path)
    return f"Upload successful.\n\n{format_attachment_line(attachment)}"
