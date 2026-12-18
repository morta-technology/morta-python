# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime

from pydantic import Field as FieldInfo

from ..._models import BaseModel
from .user_notification import UserNotification

__all__ = ["NotificationListResponse", "Metadata", "MetadataInProgress"]


class MetadataInProgress(BaseModel):
    backup_at: Optional[datetime] = FieldInfo(alias="backupAt", default=None)

    kind: Optional[str] = None

    percent: Optional[int] = None

    progress: Optional[object] = None

    project: Optional[object] = None

    public_id: Optional[str] = FieldInfo(alias="publicId", default=None)

    resource_name: Optional[str] = FieldInfo(alias="resourceName", default=None)

    resource_public_id: Optional[str] = FieldInfo(alias="resourcePublicId", default=None)

    resource_type: Optional[str] = FieldInfo(alias="resourceType", default=None)

    started_at: Optional[datetime] = FieldInfo(alias="startedAt", default=None)

    target_project: Optional[object] = FieldInfo(alias="targetProject", default=None)


class Metadata(BaseModel):
    in_progress: Optional[List[MetadataInProgress]] = None
    """The user's own duplications and CSV backups that are running, oldest first"""

    next_page_token: Optional[str] = None

    size: Optional[int] = None

    total: Optional[int] = None

    unread_count: Optional[int] = None


class NotificationListResponse(BaseModel):
    data: Optional[List[UserNotification]] = None

    metadata: Optional[Metadata] = None
