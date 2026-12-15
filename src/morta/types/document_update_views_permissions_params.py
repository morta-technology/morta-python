# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["DocumentUpdateViewsPermissionsParams"]


class DocumentUpdateViewsPermissionsParams(TypedDict, total=False):
    resource_id: Required[Annotated[str, PropertyInfo(alias="resourceId")]]
    """UUID of the document whose permissions the views follow."""

    viewer_project_permission_for_selects: Annotated[bool, PropertyInfo(alias="viewerProjectPermissionForSelects")]
    """Whether Viewers of the Hub can read the options of the views' select columns."""
