# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["DocumentRetrieveExportParams"]


class DocumentRetrieveExportParams(TypedDict, total=False):
    page_format: Annotated[Literal["A2", "A3", "A4", "letter", "legal"], PropertyInfo(alias="pageFormat")]
    """Page format for the export"""

    page_orientation: Annotated[Literal["portrait", "landscape"], PropertyInfo(alias="pageOrientation")]
    """Page orientation for the export"""

    table_links: Annotated[bool, PropertyInfo(alias="tableLinks")]
    """Include table links in the export"""
