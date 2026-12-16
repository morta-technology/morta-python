# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from ..._models import BaseModel
from .integration_file import IntegrationFile

__all__ = ["FileRetrieveSearchResponse"]


class FileRetrieveSearchResponse(BaseModel):
    data: Optional[List[IntegrationFile]] = None
