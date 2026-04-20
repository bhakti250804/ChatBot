from pydantic import BaseModel, Field

class ChatRequest(BaseModel):
    query: str = Field(..., description="The user's input query to the chatbot.", example="What is the weather in Tokyo today?")

class ChatResponse(BaseModel):
    response: str = Field(..., description="The chatbot's response to the user's query.")
