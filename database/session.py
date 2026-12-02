from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from configs.settings import project_settings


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
    
    