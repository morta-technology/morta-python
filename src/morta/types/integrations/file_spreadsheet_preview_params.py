# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Annotated, TypedDict

from ..._types import SequenceNotStr
from ..._utils import PropertyInfo

__all__ = ["FileSpreadsheetPreviewParams"]


class FileSpreadsheetPreviewParams(TypedDict, total=False):
    header_row: Annotated[Optional[int], PropertyInfo(alias="headerRow")]

    key_columns: Annotated[SequenceNotStr[str], PropertyInfo(alias="keyColumns")]

    sheet_name: Annotated[Optional[str], PropertyInfo(alias="sheetName")]
