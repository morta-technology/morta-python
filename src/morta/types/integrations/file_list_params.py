# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["FileListParams"]


class FileListParams(TypedDict, total=False):
    extensions: str
    """
    Only files with these extensions, separated by commas (`xlsx,csv`); every folder
    is listed.
    """

    parent: str
    """The `ref` of the folder to list."""

    provider: str
    """The integration (e.g. `sharepoint`), to list the top of its storage."""
