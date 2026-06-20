from fastapi import FastAPI
from app.api.auth_router import router as auth_router
from app.api.query_router import router as query_router

app = FastAPI(title="AGENTIC BANK ASSISTANT")

@app.get("/health",tags=["Health Check"])
def health_check():
    return "Bank assistant is live!"


# REGISTERING ROUTER
app.include_router(auth_router)
app.include_router(query_router)
