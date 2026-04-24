from fastmcp import FastMCP

mcp=FastMCP(name="RemoteDemo")

@mcp.tool
def add(a:float,b:float)->float:
    """Add two numbers"""
    return a+b



if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0",port=8000)
