

class UserError(Exception):
    """Base exception for users-related errors."""
    
class UserNotFoundError(UserError):
    pass