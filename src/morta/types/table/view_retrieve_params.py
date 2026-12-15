# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["ViewRetrieveParams"]


class ViewRetrieveParams(TypedDict, total=False):
    ignore_cached_options: Annotated[bool, PropertyInfo(alias="ignoreCachedOptions")]
    """Flag to indicate whether to ignore cached options in the response."""
