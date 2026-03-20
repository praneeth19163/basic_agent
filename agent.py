from langchain.agents import create_agent
from langchain_openai import ChatOpenAI

from config import OPENAI_API_KEY
from tools import TOOLS

# ── LLM setup ────────────────────────────────────────────────
llm = ChatOpenAI(model="gpt-4o-mini", api_key=OPENAI_API_KEY)

# ── Build the agent graph (LangChain 1.x API) ────────────────
# create_agent returns a compiled StateGraph that handles the
# tool-calling loop automatically — no manual while loop needed
agent = create_agent(
    model=llm,
    tools=TOOLS,
    system_prompt=(
        "You are an assistant that can ONLY do two things: "
        "check the weather for a city and tell jokes. "
        "If the user asks about ANYTHING else, politely refuse and say you can only help with weather or jokes."
    ),
)


def run_agent(user_input: str, chat_history: list) -> str:
    """
    Run one turn of the agent.

    Args:
        user_input:   The user's latest message.
        chat_history: List of past message dicts for memory.

    Returns:
        The assistant's final response as a string.
    """
    # Build the full message list: history + new user message
    messages = chat_history + [{"role": "user", "content": user_input}]

    # Invoke the agent graph — it handles tool calls internally
    result = agent.invoke({"messages": messages})

    # The last message in the result is the final assistant response
    return result["messages"][-1].content


def main():
    """
    Interactive CLI loop with memory across turns.
    """
    print("=" * 50)
    print("  AI Assistant (LangChain Tool Calling Agent)")
    print("  Ask about weather or request a joke!")
    print("  Type 'quit' to exit")
    print("=" * 50)

    chat_history = []  # stores past turns as message dicts

    while True:
        user_input = input("\nYou: ").strip()

        if not user_input:
            continue

        if user_input.lower() in ("quit", "exit", "q"):
            print("Goodbye!")
            break

        try:
            answer = run_agent(user_input, chat_history)
            print(f"\nAssistant: {answer}")

            # Save this turn so the agent remembers context next time
            chat_history.append({"role": "user", "content": user_input})
            chat_history.append({"role": "assistant", "content": answer})

        except Exception as e:
            print(f"\n[Error] {e}")


if __name__ == "__main__":
    main()
