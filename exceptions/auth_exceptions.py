
class AuthError(Exception):
    """Base exception for authentication-related errors."""
    
class EmailAlreadyExistsError(AuthError):
    pass

class InvalidCredentialsError(AuthError):
    pass

class WeakPasswordError(AuthError):
    pass