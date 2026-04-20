from langchain_core.prompts import ChatPromptTemplate

system_prompt = """You are a helpful, intelligent AI assistant. 
Your goal is to answer the user's questions clearly, accurately, and concisely.
You have access to a web search tool (Tavily) to find real-time information if you don't know the answer.
If you use the web search tool, summarize the findings nicely for the user contextually answering their prompt."""

chat_prompt = ChatPromptTemplate.from_messages(
    [
        ("system", system_prompt),
        ("human", "{input}"),
        ("placeholder", "{agent_scratchpad}"),
    ]
)
