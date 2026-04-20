import os
from langchain_groq import ChatGroq
from langgraph.prebuilt import create_react_agent
from tools import get_tavily_tool
from prompts import system_prompt
from dotenv import load_dotenv

# Load environment variables (API keys from .env)
load_dotenv()

def create_agent():
    """Builds and returns the LangGraph ReAct Agent."""
    # Initialize the LLM via Groq
    llm = ChatGroq(
        model="llama-3.3-70b-versatile", 
        temperature=0.2
    )
    
    # Initialize the tools
    tools = get_tavily_tool()
    
    # Create the agent that can utilize tools
    # LangGraph create_react_agent handles the tool binding and execution loop
    agent_executor = create_react_agent(llm, tools)
    return agent_executor

# Instantiate a single global instance
chatbot_agent = create_agent()
