# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["HubSearchResourcesParams"]


class HubSearchResourcesParams(TypedDict, total=False):
    search: Required[str]
    """Search query string"""

    process_public_id: Annotated[str, PropertyInfo(alias="processPublicId")]
    """Optional UUID of a document to restrict the search within a specific document"""
