
import uuid

from sqlalchemy import UniqueConstraint, ForeignKey, UUID
from sqlalchemy.orm import Mapped, mapped_column
from database.base import Base


class EventOccurrenceModel(Base):
    
    __tablename__ = "event_occurrences"
    
    __table_args__ = (
        UniqueConstraint(
            "event_id",
            "starts_at",
            name="uq_event_occurrence_start"
        )
    )
    
    id: Mapped[uuid.UUID] = mapped_column(
        
        UUID(as_uuid=True),
        nullable=False,
        primary_key=True,
        default=uuid.uuid4
    )
    
    event_id: Mapped
