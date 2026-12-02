import uuid
from datetime import datetime, timezone

from sqlalchemy import UUID, Boolean, DateTime, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from database.base import Base


class UserSessions(Base):
    
    __tablename__ = "user_sessions"
    
    id: Mapped[uuid.UUID] = mapped_column(
        
        UUID(as_uuid=True),
        primary_key=True,
        nullable=False,
        unique=True,
        default=uuid.uuid4
    )
    
    user_id: Mapped[uuid.UUID] = mapped_column(
        
        UUID(as_uuid=True),
        ForeignKey(
            "users.id",
            ondelete="CASCADE"
        ),
        nullable=False,
        index=True
    )
    
    hashed_refresh_token: Mapped[str] = mapped_column(
        
        String(length=255),
        unique=True,
        nullable=False,
        index=True
    )
    
    expires_at: Mapped[datetime] = mapped_column(
        
        DateTime(timezone=True),
        nullable=False,
        
    )
    
    revoke: Mapped[bool] = mapped_column(
        
        Boolean,
        nullable=False,
        default=False
    )
    
    created_at: Mapped[datetime] = mapped_column(
        
        DateTime(timezone=True),
        default= lambda: datetime.now(timezone.utc),
        nullable=False
    )