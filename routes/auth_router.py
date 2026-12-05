from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from configs.logger import get_logger
from database.session import get_db
from schema.auth import SignUpRequest
from services.auth_service import AuthService

logger = get_logger("user-route")

auth_router = APIRouter(
    prefix="/auth",
    tags=["auth"]
)


@auth_router.post("/signup")
def signup(
    data: SignUpRequest,
    db:Session = Depends(get_db)
):
    
    auth_service = AuthService(db)
    
    new_user = auth_service.signup(
        name=data.name,
        email=data.email,
        password=data.password
    )
    
    return {
        
        "user_id": new_user.id,
        "message":"User has signed up successfully"
    }
        
    
    
    