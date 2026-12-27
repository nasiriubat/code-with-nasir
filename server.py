import json
from mcp.server import MCPServer

mcp = MCPServer("my-tasks")


@mcp.tool()
def get_tasks(day: str) -> list[dict]:
    """Get my tasks for a day of the week, for example Monday."""
    tasks = json.load(open("tasks.json"))
    return [t for t in tasks if t["day"] == day]


mcp.run()
