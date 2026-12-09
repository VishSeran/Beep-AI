
import uuid

from pydantic import BaseModel, EmailStr, Field


class SignUpRequest(BaseModel):
    
    name: str = Field(
        min_length=1,
        max_length=100,
        description="user's preferred name"
    )
    
    email: EmailStr
    
    password: str = Field(
        min_length=8,
        max_length=128,
        
    )
class SignUpResponse(BaseModel):
    
    user_id: uuid.UUID
    message: str
    
class LogInRequest(BaseModel):
    
    email: str
    password: str
    
class LogInResponse(BaseModel):
    
    message: str
    user: dict
    
    
class LogOutRequest(BaseModel):
    
    user_id: uuid.UUID

class LogOutResponse(BaseModel):
    
    user_id: uuid.UUID
    message: str