# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from ..._models import BaseModel
from .integration_file import IntegrationFile

__all__ = ["FileRetrieveResponse"]


class FileRetrieveResponse(BaseModel):
    data: Optional[IntegrationFile] = None
