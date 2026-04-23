from handl_mcp.client import get_client
from handl_mcp.formatters import format_api_token_line
from handl_mcp.server import mcp


@mcp.tool(name="handl_create_api_token")
def handl_create_api_token(name: str) -> str:
    """Create a new Handl API token for the current user."""
    token = get_client().post("/api/api-tokens", json={"name": name})
    return "\n".join(
        [
            "API token created.",
            format_api_token_line(token),
            f"Full Token: {token.get('token', '')}",
        ]
    )
