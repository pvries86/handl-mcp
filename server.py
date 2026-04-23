from handl_mcp.server import mcp
import handl_mcp.tools  # noqa: F401


if __name__ == "__main__":
    # Run as a standalone HTTP server so it can sit behind a reverse proxy.
    mcp.run(
        transport="http",
        host="0.0.0.0",
        port=8000,
        path="/mcp",
        stateless_http=True,
    )
