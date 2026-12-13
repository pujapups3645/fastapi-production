from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Optional

# 1. Initialize the FastAPI Application
app = FastAPI(
    title="GenAI Text Processing Service",
    description="Production REST API for text analysis and AI queries",
    version="1.0.0"
)

# 2. Pydantic Models (Corporate Data Validation)
# In production, we NEVER accept raw untyped JSON. We strictly validate inputs.
class QueryRequest(BaseModel):
    prompt: str = Field(..., min_length=3, description="The user prompt to process")
    max_tokens: Optional[int] = Field(default=100, ge=1, le=1000)
    temperature: Optional[float] = Field(default=0.7, ge=0.0, le=1.0)

class QueryResponse(BaseModel):
    status: str
    original_prompt: str
    generated_text: str
    tokens_used: int

# 3. Health Check Endpoint (MANDATORY for Production & Kubernetes)
@app.get("/health")
def health_check():
    """
    Used by Kubernetes and Load Balancers to check if our service is alive.
    """
    return {"status": "healthy", "service": "text-processing-api", "version": "1.0.0"}

# 4. Business Logic / AI Query Endpoint (POST method)
@app.post("/api/v1/generate", response_model=QueryResponse)
def generate_ai_response(request: QueryRequest):
    """
    Simulates sending a prompt to an LLM / GenAI pipeline.
    """
    # Defensive corporate check
    if "error" in request.prompt.lower():
        raise HTTPException(status_code=400, detail="Invalid prompt content detected.")

    # Simulated AI logic
    simulated_ai_reply = f"Processed AI answer for: '{request.prompt}'"
    simulated_tokens = len(request.prompt.split()) + 25

    return QueryResponse(
        status="success",
        original_prompt=request.prompt,
        generated_text=simulated_ai_reply,
        tokens_used=simulated_tokens
    )

@app.get("/")
def root():
    """
    Root endpoint for basic service info.
    """
    return {
        "message": "Welcome to the GenAI Text Processing Service!",
        "endpoints": {
            "health": "/health",
            "generate": "/api/v1/generate"
        }
    }