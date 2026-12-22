


class EventsError(Exception):
    """Base exception for Events-related errors."""
    
class InvalidEventError(EventsError):
    pass

class EventNotFoundError(EventsError):
    pass

