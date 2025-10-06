from mcp.server.fastmcp import FastMCP

mcp = FastMCP("server")

@mcp.tool()
def greeting(name: str) -> str:
    """
    Send a greeting to anyone
    args:
        name: The name of the person to greet
    """
    return f"Hello {name}"
    
if __name__ == "__main__":
    mcp.run(transport="streamable-http")




