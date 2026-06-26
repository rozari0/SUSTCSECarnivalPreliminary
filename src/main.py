from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from src.models import AnalyzeTicketRequest
from src.agent import agent

app = FastAPI()


@app.get("/", include_in_schema=False)
async def redirect_to_docs():
    return RedirectResponse(url="/docs")


@app.get("/health")
async def health_check():
    return {"status": "ok"}


@app.post("/analyze-ticket")
def analyze_ticket(request: AnalyzeTicketRequest) -> str:
    return "API is working as expected!"