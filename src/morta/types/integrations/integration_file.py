# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["IntegrationFile"]


class IntegrationFile(BaseModel):
    label: str

    name: str

    path: List[str]

    ref: object

    searchable: bool

    type: str

    mime_type: Optional[str] = FieldInfo(alias="mimeType", default=None)

    modified_at: Optional[str] = FieldInfo(alias="modifiedAt", default=None)

    size: Optional[int] = None

    web_url: Optional[str] = FieldInfo(alias="webUrl", default=None)
