from enum import Enum

from pydantic import BaseModel, Field


class QueryType(str, Enum):
    PUBLIC = "PUBLIC"
    PRIVATE = "PRIVATE"
    ADMIN = "ADMIN"


class ClassificationResult(BaseModel):
    query_type: QueryType = Field(
        description="Banking query category"
    )

    confidence: float = Field(
        ge=0.0,
        le=1.0,
        description="Classification confidence score"
    )

    context: str = Field(
        description="Brief context about the query"
    )

    reasoning: str = Field(
        description="Reason for classification"
    )