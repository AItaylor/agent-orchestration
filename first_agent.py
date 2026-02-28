# first_agent.py

from dotenv import load_dotenv
from langchain_xai import ChatXAI
from langchain_classic import hub
from langchain_classic.agents import create_react_agent, AgentExecutor
from langchain_tavily import TavilySearch

load_dotenv()

llm = ChatXAI(model="grok-4-1-fast-non-reasoning")

tools = [TavilySearch(max_results=3)]

prompt = hub.pull("hwchase17/react-chat")

agent = create_react_agent(llm=llm, tools=tools, prompt=prompt)

agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,
    handle_parsing_errors=True,
    max_iterations=10
)

response = agent_executor.invoke(
    {
        "input": "What is the current weather in Oshawa, Ontario, Canada right now?",
        "chat_history": []  # Empty list for initial query; can be populated for follow-ups
    }
)

print("\nFinal Answer:")
print(response["output"])