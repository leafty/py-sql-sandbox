from collections.abc import Sequence
from sqlalchemy import MetaData
from py_sql_sandbox.models import BaseORM

target_metadata: Sequence[MetaData] = [BaseORM.metadata]
