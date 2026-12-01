# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel
from .summary_user import SummaryUser

__all__ = ["UserListTemplatesResponse", "Data", "DataSource"]


class DataSource(BaseModel):
    """Where the template comes from, for this user"""

    kind: Optional[Literal["organisation", "community", "hub"]] = None

    name: Optional[str] = None
    """The user's organisation, or the template's hub"""


class Data(BaseModel):
    created_by: Optional[SummaryUser] = FieldInfo(alias="createdBy", default=None)

    source: Optional[DataSource] = None
    """Where the template comes from, for this user"""


class UserListTemplatesResponse(BaseModel):
    data: Optional[List[Data]] = None

    metadata: Optional[object] = None
