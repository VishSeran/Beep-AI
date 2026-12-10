
import uuid

from pydantic import BaseModel


class UserSchema(BaseModel):
    
    name: str
    email: str
    hashed_password: str
    
class GetUserResponse(BaseModel):
    
    id:uuid.UUID
    name:str
    email:str
    
class UserNameUpdateRequest(BaseModel):
    
    name:str
    
class UserNameUpdateResponse(BaseModel):
   
    user_id:uuid.UUID
    name:str 
    message:str
    
class UserPasswordUpdateRequest(BaseModel):
    
    password:str
    
class UserPasswordUpdateResponse(BaseModel):
    
    user_id:uuid.UUID
    message:str
    
    
class UserDeleteResponse(BaseModel):
    
    user_id:uuid.UUID
    message:str
    