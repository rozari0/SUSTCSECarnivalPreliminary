from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from src.models import AnalyzeTicketRequest, AnalyzeTicketResponse
from src.agent import agent

app = FastAPI(
    title="QueueStorm Investigator API",
    description="An internal SupportOps AI copilot for a major digital finance platform.",
    version="0.1.0",
)


@app.get("/", include_in_schema=False)
async def redirect_to_docs():
    return RedirectResponse(url="/docs")


@app.get("/health")
async def health_check():
    return {"status": "ok"}


@app.post("/analyze-ticket")
async def analyze_ticket(request: AnalyzeTicketRequest) -> AnalyzeTicketResponse:
    user_prompt = request.model_dump_json()

    response: AnalyzeTicketResponse = await agent.run(user_prompt)
    response = response.output
    response.ticket_id = request.ticket_id
    return response
