# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

from .._types import SequenceNotStr

__all__ = ["TableGetStatisticsParams"]


class TableGetStatisticsParams(TypedDict, total=False):
    avg: SequenceNotStr[str]
    """Names of the columns to take the average of.

    Repeat the parameter for several columns (avg=Cost&avg=Tax).
    """

    count: SequenceNotStr[str]
    """Names of the columns to take the count of.

    Repeat the parameter for several columns (count=Cost&count=Tax).
    """

    filter: SequenceNotStr[str]
    """Filter criteria for the columns"""

    max: SequenceNotStr[str]
    """Names of the columns to take the maximum of.

    Repeat the parameter for several columns (max=Cost&max=Tax).
    """

    min: SequenceNotStr[str]
    """Names of the columns to take the minimum of.

    Repeat the parameter for several columns (min=Cost&min=Tax).
    """

    sum: SequenceNotStr[str]
    """Names of the columns to take the sum of.

    Repeat the parameter for several columns (sum=Cost&sum=Tax).
    """
