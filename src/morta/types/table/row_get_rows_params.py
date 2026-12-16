# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from datetime import datetime
from typing_extensions import Annotated, TypedDict

from ..._types import SequenceNotStr
from ..._utils import PropertyInfo

__all__ = ["RowGetRowsParams"]


class RowGetRowsParams(TypedDict, total=False):
    columns: SequenceNotStr[str]
    """Specific columns to include in the response"""

    distinct_columns: Annotated[SequenceNotStr[str], PropertyInfo(alias="distinctColumns")]
    """Columns to apply distinct filtering"""

    filter: SequenceNotStr[str]
    """Filter criteria for the table rows"""

    include_total: Annotated[bool, PropertyInfo(alias="includeTotal")]
    """Set to false to skip counting the matching rows.

    The response's total is then null, and the request is faster on a large table.
    """

    last_created_at: Annotated[Union[str, datetime], PropertyInfo(alias="lastCreatedAt", format="iso8601")]
    """Filter for rows created after this date"""

    last_updated_at: Annotated[Union[str, datetime], PropertyInfo(alias="lastUpdatedAt", format="iso8601")]
    """Filter for rows updated after this date"""

    next_page_token: Annotated[str, PropertyInfo(alias="nextPageToken")]
    """Token for fetching the next page of results.

    Pass it back exactly as returned, with the same filters and sort. The next page
    starts after the last row of the previous one.
    """

    page: int
    """Page number for pagination"""

    size: int
    """Number of items per page for pagination"""

    sort: SequenceNotStr[str]
    """Sorting criteria for the table rows"""
