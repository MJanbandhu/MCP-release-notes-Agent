from fastapi import FastAPI, Request, HTTPException
from pydantic import BaseModel
from agent_app.agent import root_agent
from dotenv import load_dotenv
import logging
import os

# Load environment variables
load_dotenv()

# Logging setup
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="MCP Agent API",
    description="AI Agent using Gemini + MCP Toolbox",
    version="1.0"
)

# Request schema
class QueryRequest(BaseModel):
    query: str

# Root endpoint
@app.get("/")
def home():
    return {
        "message": "MCP Agent API is running",
        "endpoints": ["/health", "/query", "/ask"]
    }

# Health check (important for Cloud Run)
@app.get("/health")
def health():
    return {"status": "ok"}

# Primary query endpoint
@app.post("/query")
def query_agent(request: QueryRequest):
    logger.info(f"Received query: {request.query}")

    try:
        response = root_agent.run(request.query)

        return {
            "query": request.query,
            "response": response,
            "status": "success"
        }

    except Exception as e:
        logger.exception("Error processing /query")
        raise HTTPException(status_code=500, detail=str(e))

# Alternative flexible endpoint
@app.post("/ask")
async def ask_agent(request: Request):
    try:
        body = await request.json()
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid or missing JSON body")

    user_input = body.get("query")

    if not user_input:
        raise HTTPException(status_code=400, detail="query field is required")

    logger.info(f"Received query via /ask: {user_input}")

    try:
        response = root_agent.run(user_input)

        return {
            "query": user_input,
            "response": response,
            "status": "success"
        }

    except Exception as e:
        logger.exception("Error processing /ask")
        raise HTTPException(status_code=500, detail=str(e))


# IMPORTANT: Cloud Run entrypoint
if __name__ == "__main__":
    import uvicorn

    port = int(os.environ.get("PORT", 8080))

    uvicorn.run(
        "agent_app.main:app",
        host="0.0.0.0",
        port=port,
        reload=False
    )