# langgraph_react_weather.py
# Simple ReAct agent with persistent memory using LangGraph prebuilt

import os
from dotenv import load_dotenv

load_dotenv()

from langchain_xai import ChatXAI
from langchain_tavily import TavilySearch
from langgraph.prebuilt import create_react_agent
from langgraph.checkpoint.memory import MemorySaver

# LLM and tools
llm = ChatXAI(model="grok-4-1-fast-non-reasoning")
tools = [TavilySearch(max_results=3)]

# Create ReAct agent with memory
memory = MemorySaver()
agent = create_react_agent(llm, tools, checkpointer=memory)

# Thread ID for persistence
config = {"configurable": {"thread_id": "weather-test"}}

# Helper to run a query and print result + full history
def ask(question: str):
    print(f"\nQuestion: {question}")
    response = agent.invoke(
        {"messages": [("human", question)]},
        config=config
    )
    # Print final answer
    print("Answer:", response["messages"][-1].content.strip())

    # Print full history for debugging
    print("\nStored conversation history:")
    for msg in response["messages"]:
        role = "User" if msg.type == "human" else "AI" if msg.type == "ai" else "Tool"
        content = msg.content[:200] + "..." if len(msg.content) > 200 else msg.content
        print(f"  {role}: {content}")

# Run demo
ask("Current weather in Oshawa, Ontario right now?")
ask("What was the temperature in that report?")