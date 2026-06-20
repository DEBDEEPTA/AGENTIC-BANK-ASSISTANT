from fastapi import APIRouter
from fastapi import Depends
from app.auth.dependencies import get_current_user

from app.schemas.request_schema import QueryRequest
from app.schemas.response_schema import QueryResponse
from app.services.query_services import QueryService


router = APIRouter(prefix="/query",tags=["Query"])
service = QueryService()


@router.post("",response_model=QueryResponse)
def process_query(request: QueryRequest,user=Depends(get_current_user)):

    return service.process_query(
        query=request.query,
        user_payload=user
    )