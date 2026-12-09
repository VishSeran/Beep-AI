
class SessionsError(Exception):
    """Base exception for sessions-related errors."""
    

class SessionNotFoundError(SessionsError):
    pass

class RefreshTokenExpiredError(SessionsError):
    pass

class SessionRevokedError(SessionsError):
    pass