# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

from .._types import SequenceNotStr

__all__ = ["TableDownloadCsvParams"]


class TableDownloadCsvParams(TypedDict, total=False):
    filter: SequenceNotStr[str]
    """Filter criteria for the table rows"""

    sort: SequenceNotStr[str]
    """Sorting criteria for the table rows"""
