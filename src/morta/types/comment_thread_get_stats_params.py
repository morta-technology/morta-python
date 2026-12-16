# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["CommentThreadGetStatsParams"]


class CommentThreadGetStatsParams(TypedDict, total=False):
    reference_type: Required[
        Annotated[Literal["process_section", "table", "table_view"], PropertyInfo(alias="referenceType")]
    ]
    """
    Type of the reference (table or table_view) for which to gather statistics;
    process_section is not supported for statistics and returns a 422
    """

    main_reference_id: Annotated[str, PropertyInfo(alias="mainReferenceId")]
    """UUID of the main reference for which to gather statistics"""
