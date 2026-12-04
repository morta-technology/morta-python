# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["APIKeyFieldRetrieveOptionsParams"]


class APIKeyFieldRetrieveOptionsParams(TypedDict, total=False):
    provider: Required[str]

    value: Required[str]
    """The value typed in the field the options are loaded for."""
