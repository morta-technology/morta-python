# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, Annotated, TypedDict

from ...._types import SequenceNotStr
from ...._utils import PropertyInfo

__all__ = ["ColumnDistinctParams"]


class ColumnDistinctParams(TypedDict, total=False):
    view_id: Required[str]

    filter: SequenceNotStr[str]
    """Filters to apply to the data retrieval."""

    group_columns: Annotated[SequenceNotStr[str], PropertyInfo(alias="groupColumns")]
    """Optional columns to group the distinct values."""

    size: int
    """
    The most distinct rows to read, so a multiselect column's lists can give more
    values than this. All of them when left out.
    """
