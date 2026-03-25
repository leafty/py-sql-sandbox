from py_sql_sandbox.alembic.metadata import target_metadata
from py_sql_sandbox.alembic.utils import run_migrations
from logging.config import fileConfig
from alembic.context import config

# Interpret the config file for Python logging.
# This line sets up loggers basically.
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

run_migrations(target_metadata)
