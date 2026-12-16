# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from .._models import BaseModel

__all__ = ["OrganisationPreviewResponse", "Data"]


class Data(BaseModel):
    token: Optional[str] = None

    expires: Optional[int] = None


class OrganisationPreviewResponse(BaseModel):
    data: Optional[Data] = None

    metadata: Optional[object] = None
