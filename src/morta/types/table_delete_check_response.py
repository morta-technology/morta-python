# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Optional

from pydantic import Field as FieldInfo

from .._models import BaseModel
from .named_resource import NamedResource

__all__ = ["TableDeleteCheckResponse", "Data"]


class Data(BaseModel):
    blocked: Optional[bool] = None

    broken_formulas: Optional[List[NamedResource]] = FieldInfo(alias="brokenFormulas", default=None)

    links: Optional[List[Dict[str, object]]] = None

    reason: Optional[str] = None

    table_id: Optional[str] = FieldInfo(alias="tableId", default=None)

    table_view_id: Optional[str] = FieldInfo(alias="tableViewId", default=None)

    views: Optional[List[NamedResource]] = None


class TableDeleteCheckResponse(BaseModel):
    data: Optional[Data] = None

    metadata: Optional[object] = None
