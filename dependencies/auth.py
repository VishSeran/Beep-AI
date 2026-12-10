import uuid

from fastapi import Depends, HTTPException, Request, status
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession

from configs.logger import get_logger
from database.session import get_db
from security.jwt import validate_access_token
from services.user_service import UserService

logger = get_logger("auth-dependency")


async def get_current_user(
    request: Request,
    db: AsyncSession = Depends(get_db)
):

    access_token = request.cookies.get("access_token")

    if not access_token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Not authenticated"
        )


    try:
        payload = validate_access_token(access_token)

    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired access token"
        )


    user_id_str = payload.get("sub")

    if not user_id_str:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid access token"
        )


    try:
        user_id = uuid.UUID(user_id_str)

    except (ValueError, TypeError, AttributeError):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid access token subject"
        )

    user_service = UserService(db)

    try:
        current_user = await user_service.get_user_by_id(user_id)

    except SQLAlchemyError:
        logger.exception("Database error while fetching authenticated user")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unable to authenticate request"
        )

    if not current_user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User no longer exists"
        )

    return current_user