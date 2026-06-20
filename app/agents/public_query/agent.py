from pydantic_ai import Agent

from app.agents.public_query.context_processor import ContextProcessor
from app.llm_client.mistral_model_provider import mistral_model as public_mistral_model
from app.rag.retriever import ChromaRetriever
from app.rag.collection_router import CollectionRouter
from app.schemas.public_response import PublicAgentResponse

from app.agents.public_query.prompts import PUBLIC_QUERY_SYSTEM_PROMPT

class PublicQueryHandlerAgent:

    def __init__(self):

        self.retriever = (ChromaRetriever())

        self.agent = Agent(
            model=public_mistral_model,
            output_type=PublicAgentResponse,
            system_prompt=PUBLIC_QUERY_SYSTEM_PROMPT
        )

    def handle(self,query: str):

        collections = (CollectionRouter.get_collections(query))

        retrieved_documents = (
            self.retriever
            .search_multiple_collections(
                collections=collections,
                query=query,
                top_k=20
            )
        )

        context = ContextProcessor.process_context(retrieved_documents)

        prompt = f"""
You must answer ONLY from the supplied context.

Context:

{context}

Customer Question:

{query}

Answer:
"""

        result = (self.agent.run_sync(prompt))

        return {
            "status": "SUCCESS",
            "message":result.output.answer,

            "data": {"collections_used":collections,
                     "retrieved_documents":retrieved_documents
                     }
        }