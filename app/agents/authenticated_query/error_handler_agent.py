from pydantic_ai import Agent
from app.schemas.sql_repair_response import SQLRepairResponse
from app.llm_client.mistral_model_provider import mistral_model

from app.agents.authenticated_query.prompts import ERROR_HANDLER_AGENT_PROMPT

error_handler_agent = Agent(
    model=mistral_model,
    output_type=SQLRepairResponse,
    system_prompt=ERROR_HANDLER_AGENT_PROMPT
)