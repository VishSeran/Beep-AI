
from collections.abc import AsyncGenerator

from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from configs.logger import get_logger
from configs.settings import project_settings

logger = get_logger("db-session")


engine = create_async_engine(
    url=project_settings.DATABASE_URL,
    pool_pre_ping=True,
    echo=False,
)


AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    autoflush=False,
    expire_on_commit=False,
)


async def get_db() -> AsyncGenerator[AsyncSession, None]:

    async with AsyncSessionLocal() as db:

        logger.debug("Database session created")

        try:
            yield db

        finally:
            logger.debug("Database session lifecycle completed")
