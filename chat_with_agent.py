# chat_with_agent.py
# Interactive terminal chat loop using the LangGraph agent

import sys
from agent import get_agent_executor

# Get the pre-configured agent
agent_executor = get_agent_executor()

# Thread ID for persistent conversation memory
config = {"configurable": {"thread_id": "chat-session-1"}}

print("Interactive chat with Grok-powered agent")
print("Type your message and press Enter.")
print("Commands: 'quit', 'exit', 'q' → end session | empty line → skip\n")

try:
    while True:
        try:
            user_input = input("You: ").strip()

            if user_input.lower() in {"quit", "exit", "q"}:
                print("\nGoodbye.")
                break

            if not user_input:
                continue

            print()  # visual separation

            # Invoke agent
            response = agent_executor.invoke(
                {"messages": [("human", user_input)]},
                config=config
            )

            # Print final answer
            final_msg = response["messages"][-1]
            print("Agent:", final_msg.content.strip())
            print("─" * 70)

        except KeyboardInterrupt:
            print("\nInterrupted. Goodbye.")
            sys.exit(0)

        except Exception as e:
            print(f"Error during processing: {str(e)}")
            print("Please try again or type 'quit' to exit.\n")

except KeyboardInterrupt:
    print("\nSession ended.")