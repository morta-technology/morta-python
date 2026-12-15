# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["PermissionRetrieveParams"]


class PermissionRetrieveParams(TypedDict, total=False):
    resource: Required[Literal["process", "table", "table_view"]]
    """The kind of resource for which to retrieve permissions.

    Valid options are 'process', 'table', or 'table_view'.
    """

    resource_id: Required[Annotated[str, PropertyInfo(alias="resourceId")]]
    """UUID of the resource for which to retrieve permissions."""
