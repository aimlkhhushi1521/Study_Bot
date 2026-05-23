from langchain.agents import initialize_agent, AgentType, load_tools
from langchain.memory import ConversationBufferMemory
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

load_dotenv()

# -------------------- LLM --------------------
llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0.7,
    groq_api_key=os.getenv("GROQ_API_KEY")
)

# -------------------- MEMORY --------------------
memory = ConversationBufferMemory(
    memory_key="chat_history",
    return_messages=True
)

# -------------------- TOOLS --------------------
tools = load_tools(["wikipedia"], llm=llm)

# -------------------- AGENT --------------------
agent = initialize_agent(
    tools,
    llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    memory=memory,
    verbose=False,
    max_iterations=3,
    handle_parsing_errors=True
)

# -------------------- SMART ROUTING --------------------
def needs_tool(query):
    query = query.lower()

    # Only trigger agent for REAL tool use
    tool_keywords = ["search", "wikipedia"]

    return any(k in query for k in tool_keywords)

# -------------------- MAIN --------------------
def run_smart_query(query):
    try:
        if needs_tool(query):
            result = agent.invoke({"input": query})
            return result.get("output", "No response")
        else:
            return llm.invoke(query).content

    except Exception as e:
        return "Sorry, something went wrong. Please try again."