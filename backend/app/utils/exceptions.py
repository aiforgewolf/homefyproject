"""Custom exceptions for the application"""

from fastapi import HTTPException, status


class HomefyException(Exception):
    """Base exception for Homefy application"""
    def __init__(self, message: str, code: str = "INTERNAL_ERROR"):
        self.message = message
        self.code = code
        super().__init__(self.message)


# Authentication Exceptions
class AuthenticationRequiredException(HTTPException):
    """Raised when authentication is required"""
    def __init__(self):
        super().__init__(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={
                "success": False,
                "error": {
                    "code": "AUTHENTICATION_REQUIRED",
                    "message": "Authentication credentials were not provided"
                }
            },
            headers={"WWW-Authenticate": "Bearer"},
        )


class InvalidTokenException(HTTPException):
    """Raised when token is invalid or expired"""
    def __init__(self, message: str = "Token is invalid or expired"):
        super().__init__(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={
                "success": False,
                "error": {
                    "code": "INVALID_TOKEN",
                    "message": message
                }
            },
            headers={"WWW-Authenticate": "Bearer"},
        )


class PermissionDeniedException(HTTPException):
    """Raised when user lacks permission"""
    def __init__(self, message: str = "You do not have permission to perform this action"):
        super().__init__(
            status_code=status.HTTP_403_FORBIDDEN,
            detail={
                "success": False,
                "error": {
                    "code": "PERMISSION_DENIED",
                    "message": message
                }
            }
        )


# Resource Exceptions
class ResourceNotFoundException(HTTPException):
    """Raised when resource is not found"""
    def __init__(self, resource_type: str, resource_id: str = None):
        message = f"{resource_type} not found"
        if resource_id:
            message = f"{resource_type} with id '{resource_id}' not found"

        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail={
                "success": False,
                "error": {
                    "code": "RESOURCE_NOT_FOUND",
                    "message": message,
                    "resource_type": resource_type,
                    "resource_id": resource_id
                }
            }
        )


class DuplicateResourceException(HTTPException):
    """Raised when resource already exists"""
    def __init__(self, resource_type: str, field: str, value: str):
        super().__init__(
            status_code=status.HTTP_409_CONFLICT,
            detail={
                "success": False,
                "error": {
                    "code": "DUPLICATE_RESOURCE",
                    "message": f"{resource_type} with {field} '{value}' already exists",
                    "resource_type": resource_type,
                    "field": field
                }
            }
        )


# Validation Exceptions
class ValidationException(HTTPException):
    """Raised when validation fails"""
    def __init__(self, message: str, details: list = None):
        super().__init__(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail={
                "success": False,
                "error": {
                    "code": "VALIDATION_ERROR",
                    "message": message,
                    "details": details or []
                }
            }
        )


class FileTooLargeException(HTTPException):
    """Raised when uploaded file exceeds size limit"""
    def __init__(self, max_size_mb: int):
        super().__init__(
            status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
            detail={
                "success": False,
                "error": {
                    "code": "FILE_TOO_LARGE",
                    "message": f"File size exceeds maximum allowed size of {max_size_mb}MB"
                }
            }
        )


class InvalidFileTypeException(HTTPException):
    """Raised when file type is not allowed"""
    def __init__(self, file_type: str, allowed_types: list):
        super().__init__(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={
                "success": False,
                "error": {
                    "code": "INVALID_FILE_TYPE",
                    "message": f"File type '{file_type}' is not allowed",
                    "allowed_types": allowed_types
                }
            }
        )


# Rate Limiting
class RateLimitExceededException(HTTPException):
    """Raised when rate limit is exceeded"""
    def __init__(self, retry_after: int = 60):
        super().__init__(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail={
                "success": False,
                "error": {
                    "code": "RATE_LIMIT_EXCEEDED",
                    "message": f"Too many requests. Please try again in {retry_after} seconds.",
                    "retry_after": retry_after
                }
            },
            headers={"Retry-After": str(retry_after)}
        )


# Classification Exceptions
class ClassificationFailedException(HTTPException):
    """Raised when AI classification fails"""
    def __init__(self, message: str = "Document classification failed"):
        super().__init__(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={
                "success": False,
                "error": {
                    "code": "CLASSIFICATION_FAILED",
                    "message": message
                }
            }
        )
