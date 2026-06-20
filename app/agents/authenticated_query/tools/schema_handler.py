from app.database.schema_registry import SCHEMA_REGISTRY
from pydantic_ai import RunContext
from app.agents.authenticated_query.dependencies import PrivateAgentDeps


def get_schema_tool(ctx: RunContext[PrivateAgentDeps]) -> str:

    """
    Returns database schema.
    """

    return SCHEMA_REGISTRY