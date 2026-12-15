# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["DocumentGetDeletedSectionsParams"]


class DocumentGetDeletedSectionsParams(TypedDict, total=False):
    process_section_id: Annotated[str, PropertyInfo(alias="processSectionId")]
    """Optional UUID of a specific document section to filter deleted sections"""
