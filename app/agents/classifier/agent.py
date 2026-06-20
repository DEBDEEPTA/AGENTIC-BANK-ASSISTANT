from pydantic_ai import Agent

from app.core.logger import logger
from app.llm_client.mistral_model_provider import mistral_model

from app.agents.classifier.prompts import CLASSIFIER_SYSTEM_PROMPT
from app.agents.classifier.schemas import ClassificationResult



CLASSIFIER_AGENT = Agent(
    model=mistral_model,
    output_type=ClassificationResult,
    system_prompt=CLASSIFIER_SYSTEM_PROMPT
)


class QueryClassifierAgent:

    def classify(self,query: str) -> ClassificationResult:

        logger.info(f"Received Query For Classification: {query}")

        result = CLASSIFIER_AGENT.run_sync(query)

        logger.info(f"Classification Result: {result.output}")

        return result.output


# TEST
if __name__=="__main__":

        user_query = input("Enter Your Query : ")
        classifier_agent = QueryClassifierAgent()
        response = classifier_agent.classify(user_query)

        print(response)
        print(type(response))