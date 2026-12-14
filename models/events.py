import uuid
from datetime import datetime, timezone
from typing import TYPE_CHECKING

from sqlalchemy import UUID, Boolean, DateTime, ForeignKey, Index, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.base import Base
from enums.enums import EventCategories, EventPriority, EventStatus
from models.event_notifications import EventNotification

if TYPE_CHECKING:
    from models.event_notifications import EventNotification


class Events(Base):
    
    __tablename__ = "events"
    
    __table_args__ = (
        Index("ix_events_users_starts_at", "user_id", "starts_at"),
        Index("ix_events_users_status", "user_id", "status")
    )
    
    id: Mapped[uuid.UUID] = mapped_column(
        
        UUID(as_uuid=True),
        nullable=False,
        unique=True,
        primary_key=True,
        default=uuid.uuid4
    )
    
    user_id: Mapped[uuid.UUID] = mapped_column(
        
        UUID(as_uuid=True),
        ForeignKey(
            "users.id",
            ondelete="CASCADE"
        ),
        nullable=False,
    )
    
    title: Mapped[str] = mapped_column(
        
        String(length=100),
        nullable=False,
    )
    
    category: Mapped[EventCategories] = mapped_column(
        
        String(length=64),
        nullable=False,
        default=EventCategories.PERSONAL.value
        
    )
    
    location: Mapped[str | None] = mapped_column(
        String(500),
        nullable=True,
    )
    
    description: Mapped[str] = mapped_column(
            
        String(length=255),
        nullable=False,
    )
    
    priority: Mapped[EventPriority] = mapped_column(
        
        String(length=64),
        nullable=False,
        default=EventPriority.NORMAL.value,
    )

    status: Mapped[EventStatus] = mapped_column(
        
        String(length=64),
        nullable=False,
        default=EventStatus.PENDING.value,
    )
    
    
    starts_at: Mapped[datetime] = mapped_column(
        
        DateTime(timezone=True),
        nullable=False
    )
    
    ends_at: Mapped[datetime | None] = mapped_column(
        
        DateTime(timezone=True),
        nullable=True
    )
    
    
    timezone: Mapped[str] = mapped_column(
        
        String(64),
        nullable=False,
        default="Asia/Colombo"
    )
    
    is_all_day: Mapped[bool] = mapped_column(
        
        Boolean,
        default=False,
        nullable=False
    )
    
    is_recurring: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False,
    )

    recurrence_rule: Mapped[str | None] = mapped_column(
        String(500),
        nullable=True,
    )
    
    occurrences = relationship(
        "EventOccurrenceModel",
        back_populates="event",
        cascade="all, delete-orphan"
    )
    
    notifications: Mapped[list["EventNotification"]] = relationship(
        "EventNotification",
        back_populates="event",
        cascade="all, delete-orphan",
        passive_deletes=True
        
    )
    
    completed_at: Mapped[datetime | None] = mapped_column(
        
        DateTime(timezone=True),
        nullable=True
    )
    
    cancelled_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )
    
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )
    
    updated_at: Mapped[datetime] = mapped_column(
        
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
        nullable=False
    )
    
    
        
        