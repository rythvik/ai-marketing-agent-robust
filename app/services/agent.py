# 1. Ollama LLM
from langchain_ollama import ChatOllama

# 2. Agent Execution and Tools
from langchain.chains.agent_executor import AgentExecutor
from langchain.agents.tool_calling_agent import create_tool_calling_agent

# 3. Prompting
from langchain_core.prompts import ChatPromptTemplate

# 4. Your custom tools
from app.services.tools.marketing_tools import analyze_performance, optimize_copy, get_market_trends
# 1. Initialize LLM (Ensure Ollama is running in the background)
llm = ChatOllama(model="llama3", temperature=0)

# 2. Define tools
tools = [analyze_performance, optimize_copy, get_market_trends]

# 3. Create Prompt
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a robust marketing agent. Use tools to answer queries."),
    ("human", "{input}"),
    ("placeholder", "{agent_scratchpad}"),
])

# 4. Agent Initialization (This is where the lines go)
agent = langchain.agents.create_tool_calling_agent(llm, prompt, tools)
agent_executor = langchain.chains.agent_executor.AgentExecutor(agent=agent, tools=tools)