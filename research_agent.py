from langchain_anthropic import ChatAnthropic
from langchain_community.tools.tavily_search import TavilySearchResults
from langgraph.prebuilt import create_react_agent
from langchain_core.messages import HumanMessage
import os

# ---- Setup ----
os.environ["ANTHROPIC_API_KEY"] = os.getenv("ANTHROPIC_API_KEY")
os.environ["TAVILY_API_KEY"] = os.getenv("TAVILY_API_KEY")

# ---- The LLM Brain ----
llm = ChatAnthropic(model="claude-sonnet-4-5", temperature=0)

# ---- The Tools (what actions the agent can take) ----
search_tool = TavilySearchResults(max_results=3)
tools = [search_tool]

# ---- Create the ReAct Agent ----
agent = create_react_agent(llm, tools)

# ---- Run it and print the full scratchpad ----
def run_agent(query):
    print(f"\n{'='*50}")
    print(f"QUERY: {query}")
    print(f"{'='*50}\n")

    result = agent.invoke({
        "messages": [HumanMessage(content=query)]
    })

    # Print every step so you can see ReAct working
    for message in result["messages"]:
        role = message.__class__.__name__
        print(f"[{role}]")
        print(message.content)
        print()

    print(f"{'='*50}")
    print("FINAL ANSWER:")
    print(result["messages"][-1].content)

# ---- Ask it something ----
run_agent("What are the latest developments in quantum computing and how close are we to practical quantum computers?")
