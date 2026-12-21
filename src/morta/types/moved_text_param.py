# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Required, Annotated, TypedDict

from .._utils import PropertyInfo
from .draftjs_param import DraftjsParam

__all__ = ["MovedTextParam"]


class MovedTextParam(TypedDict, total=False):
    description: Required[DraftjsParam]

    section_id: Required[Annotated[Optional[str], PropertyInfo(alias="sectionId")]]
