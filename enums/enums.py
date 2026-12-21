from enum import StrEnum


class EventCategories(StrEnum):
    
    PERSONAL = "personal"
    MEETING = "meeting"
    BIRTHDAY = "birthday"
    ANNIVERSARY = "anniversary"
    PAYMENTS = "payments"
    APPOINTMENT = "appointment"
    HEALTH = "health"
    WORK = "work"
    EDUCATION = "education"
    TRAVEL = "travel"
    FAMILY = "family"
    SOCIAL = "social"
    VEHICLE = "vehicle"
    OTHER = "other"
    
    
class EventStatus(StrEnum):
    
    SCHEDULED = "scheduled"
    PENDING = "pending"
    ACTIVE = "active"
    COMPLETED = "completed"
    CANCELLED = "cancelled"
    MISSED = "missed"

class EventPriority(StrEnum):
    LOW = "low"
    NORMAL = "normal"
    HIGH = "high"
    URGENT = "urgent"
    
class NotificationChannel(StrEnum):
    PUSH = "push"
    VOICE = "voice"
    EMAIL = "email"
    
class EventAlert(StrEnum):
    
    At_Event_Time:int
    MINUTES: int
    
class NotificationStatus(StrEnum):
    PENDING = "pending"
    SENT = "sent"
    FAILED = "failed"
    CANCELLED = "cancelled"