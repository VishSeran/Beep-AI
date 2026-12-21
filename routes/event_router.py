from fastapi import APIRouter, Depends, Request, status
from sqlalchemy.ext.asyncio import AsyncSession

from configs.logger import get_logger
from database.session import get_db
from dependencies.auth import get_current_user
from models.users import User
from schema.event_router import CreateNewEventRequest, CreateNewEventResponse
from services.event_service import EventsService

event_router = APIRouter(
    prefix="/event",
    tags=["event"]
)

logger = get_logger("event-router")

@event_router.post("/new", status_code=status.HTTP_201_CREATED, response_model= CreateNewEventResponse)
async def create_new_event(
    data:CreateNewEventRequest,
    db:AsyncSession = Depends(get_db),
    current_user:User = Depends(get_current_user) 
):
    
    user_id = current_user.id
    
    event_service = EventsService(db)
    logger.info(
        "Creating new event for user_id=%s",
        user_id
    )
    
    new_event = await event_service.create_event(
        user_id,
        data.event_data,
        data.count
    )
    
    logger.info(
        "Event created successfully: event_id=%s",
        new_event.id
    )
    
    return CreateNewEventResponse (
        event_id=new_event.id,
        message="New event has created successfully"
    )

