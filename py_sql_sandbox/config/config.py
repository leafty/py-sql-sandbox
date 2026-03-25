"""Database configuration."""

import os
from dataclasses import dataclass, field
from typing import ClassVar
from py_sql_sandbox import errors
from sqlalchemy.ext.asyncio import (
    AsyncEngine,
)


@dataclass
class DBConfig:
    """Database configuration."""

    password: str = field(repr=False)
    host: str = "localhost"
    user: str = "renku"
    port: str = "5432"
    db_name: str = "renku"
    _async_engine: ClassVar[AsyncEngine | None] = field(
        default=None, repr=False, init=False
    )
    pool_size: int = 4

    @classmethod
    def from_env(cls) -> "DBConfig":
        """Create a database configuration from environment variables."""

        pg_host = os.environ.get("DB_HOST")
        pg_user = os.environ.get("DB_USER")
        pg_port = os.environ.get("DB_PORT")
        db_name = os.environ.get("DB_NAME")
        pool_size = int(os.environ.get("DB_POOL_SIZE", "4"))
        pg_password = os.environ.get("DB_PASSWORD")
        if pg_password is None:
            raise errors.BaseError(
                message="Please provide a database password in the 'DB_PASSWORD' environment variable."
            )
        config = cls(
            password=pg_password,
            host=pg_host or "localhost",
            user=pg_user or "renku",
            port=pg_port or "5432",
            db_name=db_name or "renku",
            pool_size=pool_size,
        )
        return config

    def connection_url(self, async_client: bool = True) -> str:
        """Return an asynchronous or synchronous database connection url."""
        if async_client:
            return f"postgresql+asyncpg://{self.user}:{self.password}@{self.host}:{self.port}/{self.db_name}"
        return f"postgresql+psycopg://{self.user}:{self.password}@{self.host}:{self.port}/{self.db_name}"
