from fastapi import FastAPI

from routes.auth_route import auth_router
from routes.user_route import user_router

app = FastAPI(
    title="Beep-AI Server",
    
)

app.include_router(
    auth_router
)

app.include_router(
    user_router
)