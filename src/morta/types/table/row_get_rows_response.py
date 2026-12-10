# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Optional

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["RowGetRowsResponse", "Data", "Metadata"]


class Data(BaseModel):
    public_id: Optional[str] = FieldInfo(alias="publicId", default=None)

    row_data: Optional[Dict[str, object]] = FieldInfo(alias="rowData", default=None)

    sort_order: Optional[float] = FieldInfo(alias="sortOrder", default=None)


class Metadata(BaseModel):
    next_page_token: Optional[str] = FieldInfo(alias="nextPageToken", default=None)

    page: Optional[int] = None

    size: Optional[int] = None

    total: Optional[int] = None
    """The number of rows the request matches, counted for the first page.

    Later pages read with nextPageToken report that same count. Null when
    includeTotal is false.
    """


class RowGetRowsResponse(BaseModel):
    data: Optional[List[Data]] = None

    metadata: Optional[Metadata] = None
