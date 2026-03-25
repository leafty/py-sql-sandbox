"""Python exceptions for this package."""

from dataclasses import dataclass


@dataclass
class BaseError(Exception):
    """Base class for all exceptions."""

    status_code: int = 500
    message: str = "An unexpected error occurred"
    detail: str | None = None
    quiet: bool = False
    trace_id: str | None = None

    def __repr__(self) -> str:
        """String representation of the error."""
        return f"{self.__class__.__qualname__}: {self.message}"

    def __str__(self) -> str:
        """String representation of the error."""
        return f"{self.__class__.__qualname__}: {self.message}"
