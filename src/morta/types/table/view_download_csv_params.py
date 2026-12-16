# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Annotated, TypedDict

from ..._types import SequenceNotStr
from ..._utils import PropertyInfo

__all__ = ["ViewDownloadCsvParams"]


class ViewDownloadCsvParams(TypedDict, total=False):
    filter: SequenceNotStr[str]
    """Filters to apply to the CSV data."""

    process_id: Annotated[str, PropertyInfo(alias="processId")]
    """Optional UUID of a process to filter the data."""

    sort: SequenceNotStr[str]
    """Sorting parameters for the CSV data."""
