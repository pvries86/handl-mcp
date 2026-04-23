from pathlib import Path

from handl_mcp.client import get_client
from handl_mcp.formatters import format_email_preview
from handl_mcp.server import mcp


@mcp.tool(name="handl_preview_email_import")
def handl_preview_email_import(file_path: Path, persist_upload: bool = False) -> str:
    """Preview an Outlook .msg import before attaching it to a ticket."""
    extra_fields = {"persistUpload": "true"} if persist_upload else None
    preview = get_client().upload("/api/email-import-preview", file_path, extra_fields=extra_fields)
    return format_email_preview(preview)
