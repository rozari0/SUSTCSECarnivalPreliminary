import logging

from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from src.models import AnalyzeTicketRequest, AnalyzeTicketResponse
from src.agent import agent

logging.basicConfig(level=logging.INFO)

app = FastAPI(
    title="QueueStorm Investigator API",
    description="An internal SupportOps AI copilot for a major digital finance platform.",
    version="0.1.1",
)


@app.get("/", include_in_schema=False)
async def redirect_to_docs():
    logging.info("Redirecting to API documentation.")
    return RedirectResponse(url="/docs")


@app.get("/health")
async def health_check():
    logging.info("Health check requested.")
    return {"status": "ok"}


@app.post("/analyze-ticket")
async def analyze_ticket(request: AnalyzeTicketRequest) -> AnalyzeTicketResponse:
    try:
        user_prompt = request.model_dump_json()

        response: AnalyzeTicketResponse = await agent.run(user_prompt)
        response = response.output
        response.ticket_id = request.ticket_id
        return response
    except Exception as e:
        logging.error(f"Error during ticket analysis: {e}")
        raise HTTPException(
            status_code=500,
            detail="Internal server error during ticket analysis.",
        )
