import os
from langchain_tavily import TavilySearchResults

def get_tavily_tool():
    """Initializes and returns the Tavily Search Tool."""
    # Ensure tool throws error if API key is not present
    if "TAVILY_API_KEY" not in os.environ:
        raise ValueError("TAVILY_API_KEY not found in environment variables.")
        
    search_tool = TavilySearchResults(
        max_results=3, 
        description="A search engine optimized for comprehensive, accurate, and trusted results. Useful for answering questions about current events or unknown information. Input should be a search query."
    )
    return [search_tool]
