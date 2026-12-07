
class AuthError(Exception):
    """Base exception for authentication-related errors."""
    
class UserNotExistsError(AuthError):
    pass
    
class EmailAlreadyExistsError(AuthError):
    pass
class EmailNotFoundError(AuthError):
    pass

class InvalidCredentialsError(AuthError):
    pass

class WeakPasswordError(AuthError):
    pass