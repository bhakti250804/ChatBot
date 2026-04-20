from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from models import ChatRequest, ChatResponse
from agent import chatbot_agent

# Initialize FastAPI App
app = FastAPI(
    title="LangChain Chatbot API",
    description="A basic conversational chatbot API.",
    version="1.0.0"
)

# Add CORS Middleware to allow requests from the frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    """
    Main endpoint for interacting with the LangChain Agent.
    """
    try:
        from prompts import system_prompt
        # The langgraph agent expects a 'messages' list with the conversational history
        result = chatbot_agent.invoke({"messages": [
            ("system", system_prompt),
            ("user", request.query)
        ]})
        
        # Extracted the output format explicitly (the final AI message content)
        bot_response = result["messages"][-1].content
        return ChatResponse(response=bot_response)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/")
def read_root():
    return {"message": "Welcome to the LangChain Chatbot API. Use POST /chat to interact with the bot."}

if __name__ == "__main__":
    import uvicorn
    # This block allows you to run the server simply by using `python main.py`
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
