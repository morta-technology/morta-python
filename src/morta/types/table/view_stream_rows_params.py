# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Annotated, TypedDict

from ..._types import SequenceNotStr
from ..._utils import PropertyInfo

__all__ = ["ViewStreamRowsParams"]


class ViewStreamRowsParams(TypedDict, total=False):
    column_ids: Annotated[SequenceNotStr[str], PropertyInfo(alias="columnIds")]
    """
    Stream only these columns of the view, by id (repeat the parameter for each
    column). Every row is still sent, with its id and sort order. Leave it out to
    stream every column of the view. An id that isn't one of the view's columns is
    ignored.
    """

    filter: SequenceNotStr[str]
    """Filters to apply to the streaming data."""

    format: Literal["rows", "columnar"]
    """Wire format of the stream.

    `rows` (default) sends each row as an array; `columnar` sends each batch as
    column blobs (16-byte binary ids, little-endian float64 sort orders, typed
    dictionary indices).
    """

    page: int
    """Page number for pagination"""

    process_id: Annotated[str, PropertyInfo(alias="processId")]
    """Optional UUID of a process to filter the data."""

    size: int
    """Number of items per page for pagination"""

    sort: SequenceNotStr[str]
    """Sorting parameters for the streaming data."""
