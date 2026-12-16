# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, Annotated, TypedDict

from ..._types import SequenceNotStr
from ..._utils import PropertyInfo

__all__ = ["ColumnGetDistinctValuesParams"]


class ColumnGetDistinctValuesParams(TypedDict, total=False):
    table_id: Required[str]

    filter: SequenceNotStr[str]
    """Filter criteria for the distinct values"""

    group_columns: Annotated[SequenceNotStr[str], PropertyInfo(alias="groupColumns")]
    """Specify columns for grouping values"""
