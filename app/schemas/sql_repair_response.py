from pydantic import BaseModel
class SQLRepairResponse(BaseModel):

    corrected_sql: str
    reasoning: str