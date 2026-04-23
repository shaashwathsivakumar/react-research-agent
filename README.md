\# React Research Agent



A ReAct agent that searches the web and synthesizes answers to complex questions using LangGraph, LangChain, and Claude.



\## What it does

\- Takes any research question as input

\- Uses ReAct reasoning to decide what to search for

\- Loops through searches until it has enough information

\- Synthesizes a final answer from multiple sources



\## Tech Stack

\- LangGraph — agent loop and state management

\- LangChain — tools and LLM integration

\- Anthropic Claude — LLM reasoning

\- Tavily — web search



\## How to Run



1\. Clone the repo

2\. Create a virtual environment and install dependencies:

&#x20;  pip install -r requirements.txt

3\. Create a .env file with your API keys:

&#x20;  ANTHROPIC\_API\_KEY=your-key

&#x20;  TAVILY\_API\_KEY=your-key

4\. Run the agent:

&#x20;  python research\_agent.py



\## Example Queries

\- "What are the latest breakthroughs in quantum computing?"

\- "Compare the latest iPhone and Samsung flagship"

\- "Who is the current CEO of OpenAI and what have they done recently?"

