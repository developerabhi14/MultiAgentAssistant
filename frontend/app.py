from mcp.server.fastmcp import FastMCP
from agents.planner import PlannerAgent
from agents.memory import MemoryAgent


app=FastMCP('coordinator')

# Initialize sub agents
planner=PlannerAgent()
memory=MemoryAgent()

@app.tool()
def handle_request(user_input:str):
    # store input in memory
    memory.store("user_input, user_input")
    #plan steps
    steps=planner.plan(user_input)
    # for now just return planned steps
    return steps
