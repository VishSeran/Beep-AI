
class SessionsError(Exception):
    """Base exception for sessions-related errors."""
    

class SessionNotFoundError(SessionsError):
    pass