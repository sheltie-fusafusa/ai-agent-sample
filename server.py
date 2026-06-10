from mcp.server.fastmcp import FastMCP

mcp = FastMCP("sample-agent")

# 足し算ツール
@mcp.tool()
def add(a: int, b: int) -> int:
    return a + b

#お天気ツール
@mcp.tool()
def weather(city: str) -> str:
    return f"{city}は晴れです"

if __name__ == "__main__":
    mcp.run()
