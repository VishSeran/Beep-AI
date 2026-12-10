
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
    