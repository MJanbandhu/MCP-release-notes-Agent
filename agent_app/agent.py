from google.adk.agents import Agent
from toolbox_core import ToolboxSyncClient
from dotenv import load_dotenv
import os

load_dotenv()

toolbox_url = "https://mcp-toolbox-1046431422586.asia-south1.run.app"
toolbox = ToolboxSyncClient(toolbox_url)
 

# Load toolset
tools = toolbox.load_toolset("my_toolset")

# Define Agent
root_agent = Agent(
    name="release_notes_agent",
    model="gemini-2.5-flash",
    description="Agent to fetch latest Google Cloud updates",
    instruction="""
    You are an AI agent that provides the latest Google Cloud release updates.

        You MUST:
    - Always use the MCP tool to fetch real data from BigQuery
    - Never generate updates without using the tool
    - Only use data returned from the tool
    - Summarize updates from the last 7 days
    - Present results in a structured format including:
    - Product name
    - Description
    - Published date
    """,
    tools=tools,
)