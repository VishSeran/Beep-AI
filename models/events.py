import uuid
from datetime import datetime, timezone

from sqlalchemy import UUID, Boolean, DateTime, ForeignKey, Index, String
from sqlalchemy import Enum as SQLEnum
from sqlalchemy.orm import Mapped, mapped_column

from database.base import Base
from enums.enums import EventCategories, EventPriority, EventStatus, NotificationChannel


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
        index=True
    )
    
    title: Mapped[str] = mapped_column(
        
        String(length=100),
        nullable=False,
    )
    
    category: Mapped[EventCategories] = mapped_column(
        
        SQLEnum(
            EventCategories,
            name="event_categories",
            values_callable=lambda e:[x.value for x in e]
        ),
        nullable=False,
        default=EventCategories.PERSONAL
        
    )
    
    description: Mapped[str] = mapped_column(
            
        String(length=255),
        nullable=False,
    )
    
    priority: Mapped[EventPriority] = mapped_column(
        SQLEnum(
            EventPriority,
            name="event_priority",
            values_callable=lambda e: [x.value for x in e],
        ),
        nullable=False,
        default=EventPriority.NORMAL,
    )

    status: Mapped[EventStatus] = mapped_column(
        SQLEnum(
            EventStatus,
            name="event_status",
            values_callable=lambda e: [x.value for x in e],
        ),
        nullable=False,
        default=EventStatus.PENDING,
    )
    
    notification_channel: Mapped[NotificationChannel] = mapped_column(
        
        SQLEnum(
            NotificationChannel,
            name="notification_channel",
            values_callable=lambda e: [x.value for x in e]
            ),
        nullable=False,
        default=NotificationChannel.PUSH.value  
    )
    
    starts_at: Mapped[datetime | None] = mapped_column(
        
        DateTime(timezone=True),
        nullable=False
    )
    
    ends_at: Mapped[datetime | None] = mapped_column(
        
        DateTime(timezone=True),
        nullable=False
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
    
    
        
        