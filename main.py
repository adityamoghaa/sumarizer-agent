"""
Entrypoint for running the Summarizer Agent on Cloud Run.

This uses ADK's built-in FastAPI integration to serve the agent
over HTTP. The agent is loaded from the summarizer_agent package.
"""

import os
import uvicorn
from dotenv import load_dotenv

# Load env vars from the agent package .env
load_dotenv("summarizer_agent/.env")

from google.adk.cli.fast_api import get_fast_api_app

# Create the FastAPI app from the ADK agent
AGENT_DIR = os.path.dirname(os.path.abspath(__file__))

app = get_fast_api_app(
    agents_dir=AGENT_DIR,
    allow_origins=["*"],
    web=False,
    auto_create_session=True,
)


@app.get("/")
async def health_check():
    """Health check endpoint for Cloud Run."""
    return {"status": "ok", "agent": "summarizer_agent", "version": "1.0.0"}


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    uvicorn.run(app, host="0.0.0.0", port=port)
