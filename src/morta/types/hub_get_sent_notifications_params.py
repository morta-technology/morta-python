# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["HubGetSentNotificationsParams"]


class HubGetSentNotificationsParams(TypedDict, total=False):
    notification_id: Annotated[Optional[str], PropertyInfo(alias="notificationId")]
    """UUID of a specific notification to filter the executions"""

    page: int
    """Page number of the notification executions"""

    size: int
    """Number of notification executions per page"""
