# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from .._models import BaseModel

__all__ = ["HubPreviewResponse", "Data"]


class Data(BaseModel):
    token: Optional[str] = None

    expires: Optional[int] = None


class HubPreviewResponse(BaseModel):
    data: Optional[Data] = None

    metadata: Optional[object] = None
