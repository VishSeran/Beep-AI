
import uuid
from datetime import datetime, timezone
from typing import TYPE_CHECKING

from sqlalchemy import (
    UUID,
    CheckConstraint,
    DateTime,
    ForeignKey,
    Index,
    String,
    UniqueConstraint,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.base import Base

if TYPE_CHECKING:
    from models.event_notifications import EventNotification

class EventOccurrences(Base):
    
    __tablename__ = "event_occurrences"
    
    __table_args__ = (
        UniqueConstraint(
            "event_id",
            "starts_at",
            name="uq_event_occurrence_start",
        ),
        CheckConstraint(
            "ends_at > starts_at",
            name="ck_event_occurrence_end_after_start",
        ),
        Index(
            "ix_event_occurrences_event_starts",
            "event_id",
            "starts_at",
        ),
    )
    
    id: Mapped[uuid.UUID] = mapped_column(
        
        UUID(as_uuid=True),
        nullable=False,
        primary_key=True,
        default=uuid.uuid4
    )
    
    event_id: Mapped[uuid.UUID] = mapped_column(
        
        UUID(as_uuid=True),
        ForeignKey(
            "events.id",
            ondelete="CASCADE"
        ),
        nullable=False,
        index=True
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
    
    title: Mapped[str | None] = mapped_column(
        
        String(length=100),
        nullable=True
    )
    
    starts_at: Mapped[datetime | None] = mapped_column(
        
        DateTime(timezone=True),
        nullable=False,
        
    )
    
    ends_at: Mapped[datetime | None] = mapped_column(
        
        DateTime(timezone=True),
        nullable=False
    )
    
    occurrence_date: Mapped[datetime | None] = mapped_column(
        
        DateTime(timezone=True),
        nullable=True
    )
    
    status: Mapped[str] = mapped_column(
        String(20),
        default="scheduled",
        nullable=False,
    )
    
    
    event = relationship("Events", back_populates="occurrences")
    
    notifications: Mapped[list["EventNotification"]] = relationship(
        "EventNotification",
        back_populates="occurrence",
        cascade="all, delete-orphan",
        passive_deletes=True
        
    )
    
    create_at: Mapped[datetime] = mapped_column(
        
        DateTime(timezone=True),
        nullable=False,
        default= lambda: datetime.now(timezone.utc)
    )
    
    update_at: Mapped[datetime] = mapped_column(
            
        DateTime(timezone=True),
        nullable=False,
        default= lambda: datetime.now(timezone.utc),
        onupdate= lambda: datetime.now(timezone.utc)
    )
    