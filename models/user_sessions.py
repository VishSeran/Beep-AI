
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import DateTime, String, UUID
from database.base import Base


class UserSessions(Base):
    
    __tablename__ = "user_sessions"
    
    id: 