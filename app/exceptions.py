from fastapi import HTTPException, status


def raise_not_found_exception(detail: str = "Resource not found"):
    """Raise 404 Not Found exception."""
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=detail)


def raise_forbidden_exception(detail: str = "Not authorized to perform this action"):
    """Raise 403 Forbidden exception."""
    raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=detail)


def raise_bad_request_exception(detail: str = "Invalid request"):
    """Raise 400 Bad Request exception."""
    raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=detail)


def raise_unauthorized_exception(detail: str = "Incorrect username or password"):
    """Raise 401 Unauthorized exception with WWW-Authenticate header."""
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail=detail,
        headers={"WWW-Authenticate": "Bearer"},
    )


def raise_conflict_exception(detail: str = "Conflict occurred"):
    """Raise 409 Conflict exception (e.g., duplicate resource)."""
    raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=detail)


# Optional: Add more as needed
def raise_internal_server_error(detail: str = "Internal server error"):
    """Raise 500 Internal Server Error."""
    raise HTTPException(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=detail
    )
