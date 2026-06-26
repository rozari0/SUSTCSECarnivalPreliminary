from pydantic_ai import Agent
from dotenv import load_dotenv
from src.models import AnalyzeTicketResponse
from src.prompts import SYSTEM_PROMPT

load_dotenv()

agent = Agent(
    "openrouter:deepseek/deepseek-v4-flash",
    output_type=AnalyzeTicketResponse,
    system_prompt=SYSTEM_PROMPT,
)
