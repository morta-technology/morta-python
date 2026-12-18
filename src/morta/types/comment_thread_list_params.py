# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["CommentThreadListParams"]


class CommentThreadListParams(TypedDict, total=False):
    reference_id: Required[Annotated[str, PropertyInfo(alias="referenceId")]]
    """UUID of the reference associated with the comment threads"""

    reference_type: Required[
        Annotated[Literal["process_section", "table", "table_view"], PropertyInfo(alias="referenceType")]
    ]
    """
    Type of the reference (process_section, table, or table_view) associated with
    the comment threads
    """

    main_reference: Annotated[str, PropertyInfo(alias="mainReference")]
    """Optional main reference for additional filtering"""

    process_id: Annotated[str, PropertyInfo(alias="processId")]
    """UUID of the document a table's view is open in.

    A view filtered by the document's tags or variables shows different rows in each
    document, and only comments on rows you can see are returned.
    """
