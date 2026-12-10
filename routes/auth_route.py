from fastapi import APIRouter, Depends, Request, Response, status
from sqlalchemy.orm import Session

from configs.logger import get_logger
from database.session import get_db
from schema.auth import (
    LogInRequest,
    LogInResponse,
    LogOutResponse,
    RefreshAccessToken,
    SignUpRequest,
    SignUpResponse,
)
from services.auth_service import AuthService

logger = get_logger("user-route")

auth_router = APIRouter(
    prefix="/auth",
    tags=["auth"]
)


@auth_router.post("/signup", 
                  response_model=SignUpResponse, 
                  status_code=status.HTTP_201_CREATED)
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
    logger.info("New use has created successfully")
    
    return {
        
        "user_id": new_user.id,
        "message":"User has signed up successfully"
    }

@auth_router.post("/login", response_model=LogInResponse)
def login(
    data:LogInRequest,
    response: Response,
    db: Session = Depends(get_db),
    
):
    
    auth_service = AuthService(db)
    
    login_response = auth_service.login(
        email=data.email,
        password=data.password
    )
    
    access_token = login_response.get("access_token")
    refresh_token = login_response.get("refresh_token")
    user = login_response.get("user")
    
    response.set_cookie(
        key="access_token",
        value=access_token,
        max_age=30*60,
        httponly=True,
        secure=True,
        samesite="lax",
        
    )
    
    logger.info("Access token has set to cookies")
        
    response.set_cookie(
        key="refresh_token",
        value=refresh_token,
        max_age= 30*24*60*60,
        httponly=True,
        secure=True,
        samesite="lax"
    ) 
    
    logger.info("Refresh token has set to cookies")
    
    return {
        "message": "Logged in Successfully",
        "user": {
            "id": str(user.id),
            "name": user.name,
            "email": user.email
        }
    }
    
@auth_router.post("/logout", response_model=LogOutResponse)
def logout(
    request:Request,
    response:Response,
    db:Session = Depends(get_db)
    
):
    
    refresh_token = request.cookies.get("refresh_token")
    
    if refresh_token:
        auth_service = AuthService(db)
        auth_service.logout(
            refresh_token
        )
    
    response.delete_cookie(
        "access_token",
    )
    logger.info("Access token has deleted from cookies")
    
    response.delete_cookie(
        "refresh_token"
    )
    logger.info("Refresh token has deleted from cookies")
    
    return {
        "message": "Logged out successfully"
    }
    
@auth_router.get("/refresh", response_model=RefreshAccessToken)    
def refresh(
    request:Request,
    response:Response,
    db:Session = Depends(get_db)
):
    
    refresh_token = request.cookies.get("refresh_token")
    
    auth_service = AuthService(db)
    new_access_token = auth_service.refresh_access_token(
        refresh_token
    )
    logger.info("New access token has created")
    
    response.set_cookie(
        key="access_token",
        value=new_access_token,
        samesite="lax",
        max_age=30*60,
        secure=True,
        httponly=True
    )
    logger.info('Cookies has updated')
    
    return {
        "meesage": "Access token has refreshed"
    }
    
    