from fastapi import FastAPI

from routes.auth_route import auth_router

app = FastAPI(
    title="Beep-AI Server",
    
)

app.include_router(
    auth_router
)