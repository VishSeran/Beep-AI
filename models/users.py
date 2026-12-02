import uuid
from datetime import datetime, timezone

from sqlalchemy import UUID, DateTime, String
from sqlalchemy.orm import Mapped, mapped_column

from database.base import Base


class User(Base):
    
    __tablename__= "users"
    
    
    id: Mapped[uuid.UUID] = mapped_column(
        
        UUID(as_uuid=True),
        unique=True,
        nullable=False,
        primary_key=True,
        default=uuid.uuid4
    )
    
    email: Mapped[str] = mapped_column(
        
        String(length=255),
        nullable=False,
        unique=True,
        index=True
    )
    
    name: Mapped[str] = mapped_column(
        
        String(length=255),
        nullable=False
    )
    
    hashed_password: Mapped[str] = mapped_column(
        
        String(length=255),
        nullable=False
    )
    
    create_at: Mapped[datetime] = mapped_column(
        
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )
    
    update_at: Mapped[datetime] = mapped_column(
        
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
        nullable=False
    )