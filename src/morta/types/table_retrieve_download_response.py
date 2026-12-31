# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from .._models import BaseModel

__all__ = ["TableRetrieveDownloadResponse", "Data"]


class Data(BaseModel):
    url: Optional[str] = None


class TableRetrieveDownloadResponse(BaseModel):
    data: Optional[Data] = None

    metadata: Optional[object] = None
