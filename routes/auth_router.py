from fastapi import APIRouter


from configs.logger import get_logger

logger = get_logger("user-route")

auth_router = APIRouter(
    prefix="/auth",
    tags=["auth"]
)


@auth_router.post("/signup")
def signup(
    
)