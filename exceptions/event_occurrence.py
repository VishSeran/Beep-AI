
class EventOccurrencesError(Exception):
    """Base exception for Events-related errors."""
    
    
class EventOccurrenceNotFoundError(EventOccurrencesError):
    pass

class EventOccurrencesNotFoundError(EventOccurrencesError):
    pass