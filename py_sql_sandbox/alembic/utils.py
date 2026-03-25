from sqlalchemy import create_engine
from collections.abc import Sequence
from alembic import context
from py_sql_sandbox import errors
from sqlalchemy.sql import text
from sqlalchemy import MetaData, NullPool
from py_sql_sandbox.config import DBConfig


def run_migrations_offline(
    target_metadata: Sequence[MetaData], sync_connection_url: str
) -> None:
    """Run migrations in 'offline' mode.

    This configures the context with just a URL
    and not an Engine, though an Engine is acceptable
    here as well.  By skipping the Engine creation
    we don't even need a DBAPI to be available.

    Calls to context.execute() here emit the given string to the
    script output.

    """
    engine = create_engine(sync_connection_url, poolclass=NullPool)
    with engine.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            literal_binds=True,
            dialect_opts={"paramstyle": "named"},
            include_schemas=True,
        )
        for meta in target_metadata:
            if not meta.schema:
                raise errors.BaseError(
                    message=f"The schema name for tables {meta.tables.values()} is not set."
                )
        with context.begin_transaction():
            context.get_context()._ensure_version_table()
            connection.execute(
                text("LOCK TABLE alembic_version IN ACCESS EXCLUSIVE MODE")
            )
            context.run_migrations()


def run_migrations_online(
    target_metadata: Sequence[MetaData], sync_connection_url: str
) -> None:
    """Run migrations in 'online' mode.

    In this scenario we need to create an Engine
    and associate a connection with the context.

    """
    engine = create_engine(sync_connection_url, poolclass=NullPool)
    with engine.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            include_schemas=True,
        )
        for meta in target_metadata:
            if not meta.schema:
                raise errors.BaseError(
                    message=f"The schema name for tables {meta.tables.values()} is not set."
                )
        with context.begin_transaction():
            context.get_context()._ensure_version_table()
            connection.execute(
                text("LOCK TABLE alembic_version IN ACCESS EXCLUSIVE MODE")
            )
            context.run_migrations()


def run_migrations(target_metadata: Sequence[MetaData]) -> None:
    """Run migrations."""
    # this is the Alembic Config object, which provides
    # access to the values within the .ini file in use.
    config = DBConfig.from_env()
    sync_connection_url = config.connection_url(async_client=False)
    if context.is_offline_mode():
        run_migrations_offline(target_metadata, sync_connection_url)
    else:
        run_migrations_online(target_metadata, sync_connection_url)
