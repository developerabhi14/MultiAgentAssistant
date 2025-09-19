from mcp.server.fastmcp import FastMCP
from agents.planner import PlannerAgent
from agents.memory import MemoryAgent

app = FastMCP('Coordinator')

# Initialize sub-agents
planner = PlannerAgent()
memory = MemoryAgent()

@app.tool()
def handle_request(user_input: str):
    # Store input in memory
    memory.store("user_input", user_input)
    
    # Plan steps
    steps = planner.plan(user_input)
    
    # For now, just return planned steps
    return steps