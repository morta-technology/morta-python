# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["FileRetrieveSearchParams"]


class FileRetrieveSearchParams(TypedDict, total=False):
    query: Required[str]

    within: Required[str]
    """The `ref` of the folder to search."""

    extensions: str
    """Only files with these extensions, separated by commas (`xlsx,csv`)."""
