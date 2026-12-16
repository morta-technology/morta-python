# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Annotated, TypedDict

from ..._types import SequenceNotStr
from ..._utils import PropertyInfo

__all__ = ["ViewStatsParams"]


class ViewStatsParams(TypedDict, total=False):
    avg: SequenceNotStr[str]
    """Names of the columns to take the average of.

    Repeat the parameter for several columns (avg=Cost&avg=Tax). A column the view
    doesn't show is refused.
    """

    count: SequenceNotStr[str]
    """Names of the columns to take the count of.

    Repeat the parameter for several columns (count=Cost&count=Tax). A column the
    view doesn't show is refused.
    """

    filter: SequenceNotStr[str]
    """Filters to apply to the statistical data retrieval."""

    max: SequenceNotStr[str]
    """Names of the columns to take the maximum of.

    Repeat the parameter for several columns (max=Cost&max=Tax). A column the view
    doesn't show is refused.
    """

    min: SequenceNotStr[str]
    """Names of the columns to take the minimum of.

    Repeat the parameter for several columns (min=Cost&min=Tax). A column the view
    doesn't show is refused.
    """

    process_id: Annotated[str, PropertyInfo(alias="processId")]
    """Optional UUID of a process to filter the data."""

    sum: SequenceNotStr[str]
    """Names of the columns to take the sum of.

    Repeat the parameter for several columns (sum=Cost&sum=Tax). A column the view
    doesn't show is refused.
    """
