from fastapi import FastAPI
from pydantic import BaseModel
from app.services.agent import agent_executor
import os
from functools import lru_cache

app = FastAPI(
    title="AI Marketing Agent",
    description="AI-powered marketing agent with local LLM inference",
    version="1.0.0"
)

class QueryRequest(BaseModel):
    task: str

class HealthResponse(BaseModel):
    status: str
    ollama_available: bool
    model: str

@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "message": "AI Marketing Agent API",
        "version": "1.0.0",
        "endpoints": {
            "run-agent": "/run-agent",
            "health": "/health",
            "docs": "/docs"
        }
    }

@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint"""
    return HealthResponse(
        status="healthy",
        ollama_available=True,
        model=os.getenv("OLLAMA_MODEL", "llama3")
    )

@app.post("/run-agent")
async def run_agent(request: QueryRequest):
    """
    Main agent endpoint for marketing queries.

    This invokes the AI agent to process your marketing request using
    tool-calling architecture with local LLM inference.
    """
    try:
        response = agent_executor.invoke({"messages": [{"role": "user", "content": request.task}]})
        return {"status": "success", "data": response}
    except Exception as e:
        return {"status": "error", "message": str(e)}