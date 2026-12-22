# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Iterable, Optional
from typing_extensions import Literal, Required, Annotated, TypeAlias, TypedDict

from ..._types import SequenceNotStr
from ..._utils import PropertyInfo
from .table_column_join_param import TableColumnJoinParam
from ..base_request_context_param import BaseRequestContextParam

__all__ = ["JoinUpdateParams", "DataColumn", "DataColumnUnionMember1"]


class JoinUpdateParams(TypedDict, total=False):
    table_id: Required[str]

    context: BaseRequestContextParam

    data_columns: Annotated[SequenceNotStr[DataColumn], PropertyInfo(alias="dataColumns")]

    is_one_to_many: Annotated[bool, PropertyInfo(alias="isOneToMany")]

    join_columns: Annotated[Iterable[TableColumnJoinParam], PropertyInfo(alias="joinColumns")]

    join_view_id: Annotated[str, PropertyInfo(alias="joinViewId")]


class DataColumnUnionMember1(TypedDict, total=False):
    source_column_id: Required[Annotated[str, PropertyInfo(alias="sourceColumnId")]]

    aggregate: Optional[Literal["count", "count_distinct", "sum", "average", "min", "max", "first"]]


DataColumn: TypeAlias = Union[str, DataColumnUnionMember1]
