from fastmcp import FastMCP

# This is the shared FastMCP app instance.
# Every file in handl_mcp/tools registers tools on this object.
mcp = FastMCP("handl")
