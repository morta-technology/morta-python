# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

from .moved_text_param import MovedTextParam
from .base_request_context_param import BaseRequestContextParam

__all__ = ["DocumentUpdateMoveTextParams"]


class DocumentUpdateMoveTextParams(TypedDict, total=False):
    destination: Required[MovedTextParam]

    source: Required[MovedTextParam]

    context: BaseRequestContextParam
