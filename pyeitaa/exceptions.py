class EitaaError(Exception):
    """Base exception for all Eitaa errors"""
    pass


class EitaaAuthError(EitaaError):
    """Invalid token or unauthorized access"""
    pass


class EitaaAPIError(EitaaError):
    """General API error from server"""
    pass


class EitaaValidationError(EitaaError):
    """Invalid input from user"""
    pass


class EitaaFileError(EitaaError):
    """File related errors"""
    pass