from pathlib import Path

from handl_mcp.client import get_client
from handl_mcp.formatters import format_import_email_result
from handl_mcp.server import mcp


@mcp.tool(name="handl_import_email_to_ticket")
def handl_import_email_to_ticket(id: str, file_path: Path) -> str:
    """Import an Outlook .msg file into an existing Handl ticket."""
    result = get_client().upload(f"/api/tickets/{id}/import-email", file_path)
    return format_import_email_result(result)
