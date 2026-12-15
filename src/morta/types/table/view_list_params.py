# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["ViewListParams"]


class ViewListParams(TypedDict, total=False):
    ignore_columns: Annotated[bool, PropertyInfo(alias="ignoreColumns")]
    """Flag to indicate whether to ignore column data in the response."""
