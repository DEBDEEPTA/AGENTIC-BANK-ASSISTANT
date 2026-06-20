from pydantic_ai import Agent
from pydantic_ai import RunContext

from app.database.schema_registry import get_schema_context
from app.llm_client.mistral_model_provider import mistral_model
from app.schemas.private_query_response import PrivateAgentResponse

from app.agents.authenticated_query.dependencies import PrivateAgentDeps
from app.agents.authenticated_query.tools.schema_handler import get_schema_tool
from app.agents.authenticated_query.tools.sql_executor import sql_executor_tool
from app.agents.authenticated_query.error_handler_agent import error_handler_agent


from app.agents.authenticated_query.prompts import PRIVATE_AGENT_PROMPT

class AuthenticatedQueryHandlerAgent:

    def _register_tools(self):

        @self.agent.tool
        def get_schema(ctx: RunContext[PrivateAgentDeps]):
            return get_schema_tool(ctx)

        @self.agent.tool
        def execute_sql(ctx: RunContext[PrivateAgentDeps],sql_query: str):
            return sql_executor_tool(sql_query)

        @self.agent.tool
        async def fix_sql(ctx: RunContext[PrivateAgentDeps],failed_query: str,error_message: str):
            schema_context = get_schema_context()
            result = (await error_handler_agent.run(
                f"""
                Database Schema:{schema_context}
                Failed Query:{failed_query}
                Database Error:{error_message}
                Generate corrected SQL.
            """)
            )

            return result.output.corrected_sql

    def _register_prompts(self):
        @self.agent.system_prompt
        def account_context(ctx: RunContext[PrivateAgentDeps]):
                if ctx.deps.role.lower() == "admin":

                    return f"""
        Authenticated User

        Role:
        {ctx.deps.role}

        Admin ID:
        {ctx.deps.customer_id}

        Privileges:

        1. Can access ALL records in the database.

        2. Can query any customer.

        3. Can perform joins across all tables.

        4. Can view customer profile information.

        5. Can view account information.

        6. Can view transaction history.

        IMPORTANT RULES:

        - Only SELECT statements are allowed.
        - UPDATE is prohibited.
        - DELETE is prohibited.
        - INSERT is prohibited.
        - DROP is prohibited.
        - ALTER is prohibited.
        - TRUNCATE is prohibited.

        Generate valid MySQL SELECT queries only.
        """

                return f"""
        Authenticated User

        Role:
        {ctx.deps.role}

        Customer ID:
        {ctx.deps.customer_id}

        Account Number:
        {ctx.deps.account_no}

        Privileges:

        1. Can access ONLY their own records.

        2. Must never access another customer's data.

        IMPORTANT RULES:

        - Restrict all queries to account number:

        {ctx.deps.account_no}

        - Only SELECT statements are allowed.
        - UPDATE is prohibited.
        - DELETE is prohibited.
        - INSERT is prohibited.
        - DROP is prohibited.
        - ALTER is prohibited.
        - TRUNCATE is prohibited.

        Generate valid MySQL SELECT queries only.
        """



    def __init__(self):

        self.agent = Agent(
            model=mistral_model,
            deps_type=PrivateAgentDeps,
            output_type=PrivateAgentResponse,
            system_prompt=PRIVATE_AGENT_PROMPT
        )

        self._register_tools()
        self._register_prompts()

    def handle(self,query: str,user_payload: dict):

        if user_payload["role"] == "customer":

            deps = PrivateAgentDeps(
                role=user_payload["role"],
                customer_id=user_payload["customer_id"],
                account_no=user_payload["account_no"]
            )

        else:

            deps = PrivateAgentDeps(
                role=user_payload["role"],
                admin_id=user_payload["admin_id"]
            )

        result = self.agent.run_sync(query,deps=deps)

        return {
            "status": "SUCCESS" if result.output.success else "FAILED",
            "message": result.output.answer,
            "data": result.output.data
        }