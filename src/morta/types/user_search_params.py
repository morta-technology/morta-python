# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["UserSearchParams"]


class UserSearchParams(TypedDict, total=False):
    query: Required[str]
    """Query string for searching users"""

    process_id: Annotated[str, PropertyInfo(alias="processId")]
    """Process ID to restrict search"""

    project_id: Annotated[str, PropertyInfo(alias="projectId")]
    """Hub ID to restrict search"""

    table_view_id: Annotated[str, PropertyInfo(alias="tableViewId")]
    """Table View ID to restrict search"""
