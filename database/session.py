from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from configs.logger import get_logger
from configs.settings import project_settings

logger = get_logger("DB_session")

engine = create_engine(
    url= project_settings.DATABASE_URL,
    pool_pre_ping=True,
    echo=False
)

DB_Session = sessionmaker(
    bind=engine,
    autoflush=False,
    expire_on_commit=False
)

def get_db() -> Generator[Session, None, None]:
    
    db = DB_Session()
    logger.info("DB session is created")
    
    try:
        logger.info("Database session yield to request")
        yield db
        
    finally:
        logger.info("Closing database session")
        db.close()
        logger.info("Database session closed")
    
    