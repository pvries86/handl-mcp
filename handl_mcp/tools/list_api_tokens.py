from handl_mcp.client import get_client
from handl_mcp.formatters import format_api_token_line
from handl_mcp.server import mcp


@mcp.tool(name="handl_list_api_tokens")
def handl_list_api_tokens() -> str:
    """List API tokens for the current Handl user."""
    tokens = get_client().get("/api/api-tokens") or []
    if not tokens:
        return "No API tokens found."
    return "\n".join(format_api_token_line(token) for token in tokens)
