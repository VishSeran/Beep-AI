import uuid
from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import (
    CheckConstraint,
    DateTime,
    ForeignKey,
    Index,
    Integer,
    String,
    UniqueConstraint,
    func,
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.base import Base
from enums.enums import NotificationChannel, NotificationStatus

if TYPE_CHECKING:
    from models.event_occurence import EventOccurrences


class EventNotification(Base):

    __tablename__ = "event_notifications"

    
    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )
    
    occurrence_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey(
            "event_occurrences.id",
            ondelete="CASCADE",
        ),
        nullable=False,
    )

    
    channel: Mapped[NotificationChannel] = mapped_column(
        
        String(length=64),
        nullable=False,
        default=NotificationChannel.PUSH.value,
    )

    
    minutes_before: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=0,
    )

    
    scheduled_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
    )

    
    status: Mapped[NotificationStatus] = mapped_column(
        
        String(length=64),
        nullable=False,
        default=NotificationStatus.PENDING.value,
    )

    
    sent_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    
    retry_count: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=0,
    )

    
    last_error: Mapped[str | None] = mapped_column(
        String(1000),
        nullable=True,
    )

    
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )

    occurrence: Mapped["EventOccurrences"] = relationship(
        "EventOccurrences",
        back_populates="notifications"
    )

  
    __table_args__ = (
        CheckConstraint(
            "minutes_before >= 0",
            name="ck_event_notifications_minutes_before",
        ),
        CheckConstraint(
            "retry_count >= 0",
            name="ck_event_notifications_retry_count",
        ),
        Index(
            "ix_event_notifications_status_scheduled",
            "status",
            "scheduled_at",
        ),
        Index(
            "ix_event_notifications_occurrence_id",
            "occurrence_id",
        ),
        UniqueConstraint(
            "occurrence_id",
            "channel",
            "minutes_before",
            name="uq_occurrence_notification_reminder",
        ),
    )