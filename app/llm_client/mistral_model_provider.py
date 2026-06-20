from pydantic_ai.models.mistral import MistralModel
from pydantic_ai.providers.mistral import MistralProvider
from app.core.config import settings


mistral_model = MistralModel(
    model_name= settings.MISTRAL_MODEL,
    provider= MistralProvider(api_key=settings.MISTRAL_API_KEY)
 )