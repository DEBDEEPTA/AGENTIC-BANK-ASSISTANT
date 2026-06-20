from app.schemas.response_schema import QueryResponse
from app.agents.classifier.schemas import QueryType
from app.agents.classifier.agent import QueryClassifierAgent
from app.agents.public_query.agent import PublicQueryHandlerAgent

from app.agents.authenticated_query.agent import AuthenticatedQueryHandlerAgent
from app.agents.authenticated_query.dependencies import PrivateAgentDeps

class QueryService:

    def __init__(self):

        self.classifier = QueryClassifierAgent()
        self.public_agent = PublicQueryHandlerAgent()
        self.auth_agent =  AuthenticatedQueryHandlerAgent()

    def process_query(self,query: str, user_payload: dict | None) -> QueryResponse:
        classification = self.classifier.classify(query)

        # PUBLIC
        if classification.query_type == QueryType.PUBLIC:

            result = self.public_agent.handle(query)
            return QueryResponse(**result)

        # PRIVATE
        if classification.query_type == QueryType.PRIVATE:

            if not user_payload:

                return QueryResponse(
                    status="UNAUTHORIZED",
                    message=
                    "PRIVATE LEVEL QUERY : Please login as customer"
                )

            if user_payload["role"] not in ["customer", "admin"]:

                return QueryResponse(
                    status="UNAUTHORIZED",
                    message=
                    "PRIVATE QUERY REQUIRES CUSTOMER LOGIN"
                )

            result = self.auth_agent.handle(query, user_payload=user_payload)

            return QueryResponse(**result)


        # ADMIN
        if classification.query_type == QueryType.ADMIN:

            if not user_payload:

                return QueryResponse(
                    status="UNAUTHORIZED",
                    message=
                    "ADMIN LEVEL QUERY : Please login as admin"
                )

            if user_payload["role"] != "admin":

                return QueryResponse(
                    status="UNAUTHORIZED",
                    message=
                    "ADMIN QUERY REQUIRES ADMIN LOGIN"
                )

            result = self.auth_agent.handle(query, user_payload=user_payload)

            return QueryResponse(**result)

        return QueryResponse(
            status="FAILED",
            message="Unknown Query Type"
        )