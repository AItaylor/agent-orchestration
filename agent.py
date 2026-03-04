# agent.py
# Core LangGraph ReAct agent with persistent memory (MemorySaver)

import os
from dotenv import load_dotenv

load_dotenv()

from langchain_xai import ChatXAI
from langchain_tavily import TavilySearch
from langchain.agents import create_agent
from langgraph.checkpoint.memory import MemorySaver

# LLM configuration
llm = ChatXAI(model="grok-4-1-fast-non-reasoning")

# Tools
tools = [TavilySearch(max_results=3)]

# Memory (in-memory checkpointer - can be replaced with SqliteSaver, etc.)
memory = MemorySaver()

# Create the agent
agent_executor = create_agent(
    model=llm,
    tools=tools,
    checkpointer=memory
)

def get_agent_executor():
    """Return the configured agent executor for use in other modules."""
    return agent_executor