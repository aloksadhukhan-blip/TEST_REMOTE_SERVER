from fastmcp import FastMCP

# Create an MCP server
mcp = FastMCP("Demo1111",server="0.0.0.0",port=8000)


# Add an addition tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

if __name__ == "__main__":
    mcp.run(transport="streamable-http")