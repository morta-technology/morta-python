# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["UserToIntegration"]


class UserToIntegration(BaseModel):
    expires_at: Optional[datetime] = FieldInfo(alias="expiresAt", default=None)

    is_connected: Optional[object] = FieldInfo(alias="isConnected", default=None)

    provider: Optional[str] = None

    region: Optional[str] = None
