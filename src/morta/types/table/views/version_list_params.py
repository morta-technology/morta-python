# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from datetime import datetime
from typing_extensions import Annotated, TypedDict

from ...._utils import PropertyInfo

__all__ = ["VersionListParams"]


class VersionListParams(TypedDict, total=False):
    before_created_at: Annotated[Union[str, datetime], PropertyInfo(alias="beforeCreatedAt", format="iso8601")]
    """List the versions older than this one, by its createdAt as the API gave it.

    Send it with beforeId.
    """

    before_id: Annotated[str, PropertyInfo(alias="beforeId")]
    """The id of the version beforeCreatedAt is from."""

    limit: int
    """The most versions to return, 50 unless sent.

    When it's sent, the published version is listed only in its own place.
    """
