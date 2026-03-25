"""Declarative base for SQLAchemy ."""

from sqlalchemy import (
    MetaData,
)
from sqlalchemy.orm import (
    DeclarativeBase,
    MappedAsDataclass,
)


metadata_obj = MetaData(schema="gateway")


class BaseORM(MappedAsDataclass, DeclarativeBase):
    """Base class for all ORM classes."""

    metadata = metadata_obj
