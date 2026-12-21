from fastapi import APIRouter, Request, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from database.session import get_db
from dependencies.auth import get_current_user
from models.users import User

event_router = APIRouter(
    prefix="/event",
    tags=["event"]
)


@event_router.post("/new")
async def create_new_event(
    request:Request,
    data,
    db:AsyncSession = Depends(get_db),
    current_user:User = Depends(get_current_user) 
):
    
    user_id = current_user.id

