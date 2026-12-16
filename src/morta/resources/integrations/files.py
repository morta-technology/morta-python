# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional

import httpx

from ..._types import Body, Omit, Query, Headers, NoneType, NotGiven, SequenceNotStr, omit, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    BinaryAPIResponse,
    AsyncBinaryAPIResponse,
    StreamedBinaryAPIResponse,
    AsyncStreamedBinaryAPIResponse,
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    to_custom_raw_response_wrapper,
    async_to_streamed_response_wrapper,
    to_custom_streamed_response_wrapper,
    async_to_custom_raw_response_wrapper,
    async_to_custom_streamed_response_wrapper,
)
from ..._base_client import make_request_options
from ...types.integrations import (
    file_list_params,
    file_retrieve_search_params,
    file_retrieve_download_params,
    file_spreadsheet_preview_params,
)
from ...types.integrations.file_list_response import FileListResponse
from ...types.integrations.file_retrieve_response import FileRetrieveResponse
from ...types.integrations.file_retrieve_search_response import FileRetrieveSearchResponse

__all__ = ["FilesResource", "AsyncFilesResource"]


class FilesResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> FilesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/morta-technology/morta-python#accessing-raw-response-data-eg-headers
        """
        return FilesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> FilesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/morta-technology/morta-python#with_streaming_response
        """
        return FilesResourceWithStreamingResponse(self)

    def retrieve(
        self,
        ref: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FileRetrieveResponse:
        """
        The file or folder a `ref` names, with the folders it's in from the top of the
        storage (`path`).

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not ref:
            raise ValueError(f"Expected a non-empty value for `ref` but received {ref!r}")
        return self._get(
            path_template("/v1/integrations/files/{ref}", ref=ref),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=FileRetrieveResponse,
        )

    def list(
        self,
        *,
        extensions: str | Omit = omit,
        parent: str | Omit = omit,
        provider: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FileListResponse:
        """
        Lists what's at the top of an integration's storage (for SharePoint, its sites),
        given `provider`, or what's in a folder, given the folder's `ref` as `parent`:
        folders first, then files. Open a folder by listing it as `parent` in turn. Each
        folder or file has a `ref` that names it to the other file endpoints, whatever
        the integration. Uses your own connection to the integration, so lists only what
        it lets you see.

        Args:
          extensions: Only files with these extensions, separated by commas (`xlsx,csv`); every folder
              is listed.

          parent: The `ref` of the folder to list.

          provider: The integration (e.g. `sharepoint`), to list the top of its storage.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/v1/integrations/files",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "extensions": extensions,
                        "parent": parent,
                        "provider": provider,
                    },
                    file_list_params.FileListParams,
                ),
            ),
            cast_to=FileListResponse,
        )

    def retrieve_download(
        self,
        ref: str,
        *,
        inline: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BinaryAPIResponse:
        """
        The contents of the file a `ref` names, read from the integration as they're
        sent. With `inline=true`, a PDF, an image or plain text is sent to be shown in
        the browser; anything else is always sent as a download.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not ref:
            raise ValueError(f"Expected a non-empty value for `ref` but received {ref!r}")
        extra_headers = {"Accept": "application/octet-stream", **(extra_headers or {})}
        return self._get(
            path_template("/v1/integrations/files/{ref}/download", ref=ref),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"inline": inline}, file_retrieve_download_params.FileRetrieveDownloadParams),
            ),
            cast_to=BinaryAPIResponse,
        )

    def retrieve_search(
        self,
        *,
        query: str,
        within: str,
        extensions: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FileRetrieveSearchResponse:
        """
        Lists the files in a folder, in any of the folders under it, whose names hold
        every word searched for, each with the folders it's in (`path`). Only folders
        listed with `searchable` can be searched (for SharePoint, a document library or
        a folder in one). At most 50 files.

        Args:
          within: The `ref` of the folder to search.

          extensions: Only files with these extensions, separated by commas (`xlsx,csv`).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/v1/integrations/files/search",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "query": query,
                        "within": within,
                        "extensions": extensions,
                    },
                    file_retrieve_search_params.FileRetrieveSearchParams,
                ),
            ),
            cast_to=FileRetrieveSearchResponse,
        )

    def spreadsheet_preview(
        self,
        ref: str,
        *,
        header_row: Optional[int] | Omit = omit,
        key_columns: SequenceNotStr[str] | Omit = omit,
        sheet_name: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Reads an Excel or CSV file in an integration's storage as a sync of the file's
        rows would, and returns its sheets, its columns with the kind each would be made
        with, its first rows, and, when key columns are given, how many rows have no key
        and how many share one.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not ref:
            raise ValueError(f"Expected a non-empty value for `ref` but received {ref!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._post(
            path_template("/v1/integrations/files/{ref}/spreadsheet-preview", ref=ref),
            body=maybe_transform(
                {
                    "header_row": header_row,
                    "key_columns": key_columns,
                    "sheet_name": sheet_name,
                },
                file_spreadsheet_preview_params.FileSpreadsheetPreviewParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class AsyncFilesResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncFilesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/morta-technology/morta-python#accessing-raw-response-data-eg-headers
        """
        return AsyncFilesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncFilesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/morta-technology/morta-python#with_streaming_response
        """
        return AsyncFilesResourceWithStreamingResponse(self)

    async def retrieve(
        self,
        ref: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FileRetrieveResponse:
        """
        The file or folder a `ref` names, with the folders it's in from the top of the
        storage (`path`).

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not ref:
            raise ValueError(f"Expected a non-empty value for `ref` but received {ref!r}")
        return await self._get(
            path_template("/v1/integrations/files/{ref}", ref=ref),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=FileRetrieveResponse,
        )

    async def list(
        self,
        *,
        extensions: str | Omit = omit,
        parent: str | Omit = omit,
        provider: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FileListResponse:
        """
        Lists what's at the top of an integration's storage (for SharePoint, its sites),
        given `provider`, or what's in a folder, given the folder's `ref` as `parent`:
        folders first, then files. Open a folder by listing it as `parent` in turn. Each
        folder or file has a `ref` that names it to the other file endpoints, whatever
        the integration. Uses your own connection to the integration, so lists only what
        it lets you see.

        Args:
          extensions: Only files with these extensions, separated by commas (`xlsx,csv`); every folder
              is listed.

          parent: The `ref` of the folder to list.

          provider: The integration (e.g. `sharepoint`), to list the top of its storage.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/v1/integrations/files",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "extensions": extensions,
                        "parent": parent,
                        "provider": provider,
                    },
                    file_list_params.FileListParams,
                ),
            ),
            cast_to=FileListResponse,
        )

    async def retrieve_download(
        self,
        ref: str,
        *,
        inline: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncBinaryAPIResponse:
        """
        The contents of the file a `ref` names, read from the integration as they're
        sent. With `inline=true`, a PDF, an image or plain text is sent to be shown in
        the browser; anything else is always sent as a download.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not ref:
            raise ValueError(f"Expected a non-empty value for `ref` but received {ref!r}")
        extra_headers = {"Accept": "application/octet-stream", **(extra_headers or {})}
        return await self._get(
            path_template("/v1/integrations/files/{ref}/download", ref=ref),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"inline": inline}, file_retrieve_download_params.FileRetrieveDownloadParams
                ),
            ),
            cast_to=AsyncBinaryAPIResponse,
        )

    async def retrieve_search(
        self,
        *,
        query: str,
        within: str,
        extensions: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FileRetrieveSearchResponse:
        """
        Lists the files in a folder, in any of the folders under it, whose names hold
        every word searched for, each with the folders it's in (`path`). Only folders
        listed with `searchable` can be searched (for SharePoint, a document library or
        a folder in one). At most 50 files.

        Args:
          within: The `ref` of the folder to search.

          extensions: Only files with these extensions, separated by commas (`xlsx,csv`).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/v1/integrations/files/search",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "query": query,
                        "within": within,
                        "extensions": extensions,
                    },
                    file_retrieve_search_params.FileRetrieveSearchParams,
                ),
            ),
            cast_to=FileRetrieveSearchResponse,
        )

    async def spreadsheet_preview(
        self,
        ref: str,
        *,
        header_row: Optional[int] | Omit = omit,
        key_columns: SequenceNotStr[str] | Omit = omit,
        sheet_name: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Reads an Excel or CSV file in an integration's storage as a sync of the file's
        rows would, and returns its sheets, its columns with the kind each would be made
        with, its first rows, and, when key columns are given, how many rows have no key
        and how many share one.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not ref:
            raise ValueError(f"Expected a non-empty value for `ref` but received {ref!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._post(
            path_template("/v1/integrations/files/{ref}/spreadsheet-preview", ref=ref),
            body=await async_maybe_transform(
                {
                    "header_row": header_row,
                    "key_columns": key_columns,
                    "sheet_name": sheet_name,
                },
                file_spreadsheet_preview_params.FileSpreadsheetPreviewParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class FilesResourceWithRawResponse:
    def __init__(self, files: FilesResource) -> None:
        self._files = files

        self.retrieve = to_raw_response_wrapper(
            files.retrieve,
        )
        self.list = to_raw_response_wrapper(
            files.list,
        )
        self.retrieve_download = to_custom_raw_response_wrapper(
            files.retrieve_download,
            BinaryAPIResponse,
        )
        self.retrieve_search = to_raw_response_wrapper(
            files.retrieve_search,
        )
        self.spreadsheet_preview = to_raw_response_wrapper(
            files.spreadsheet_preview,
        )


class AsyncFilesResourceWithRawResponse:
    def __init__(self, files: AsyncFilesResource) -> None:
        self._files = files

        self.retrieve = async_to_raw_response_wrapper(
            files.retrieve,
        )
        self.list = async_to_raw_response_wrapper(
            files.list,
        )
        self.retrieve_download = async_to_custom_raw_response_wrapper(
            files.retrieve_download,
            AsyncBinaryAPIResponse,
        )
        self.retrieve_search = async_to_raw_response_wrapper(
            files.retrieve_search,
        )
        self.spreadsheet_preview = async_to_raw_response_wrapper(
            files.spreadsheet_preview,
        )


class FilesResourceWithStreamingResponse:
    def __init__(self, files: FilesResource) -> None:
        self._files = files

        self.retrieve = to_streamed_response_wrapper(
            files.retrieve,
        )
        self.list = to_streamed_response_wrapper(
            files.list,
        )
        self.retrieve_download = to_custom_streamed_response_wrapper(
            files.retrieve_download,
            StreamedBinaryAPIResponse,
        )
        self.retrieve_search = to_streamed_response_wrapper(
            files.retrieve_search,
        )
        self.spreadsheet_preview = to_streamed_response_wrapper(
            files.spreadsheet_preview,
        )


class AsyncFilesResourceWithStreamingResponse:
    def __init__(self, files: AsyncFilesResource) -> None:
        self._files = files

        self.retrieve = async_to_streamed_response_wrapper(
            files.retrieve,
        )
        self.list = async_to_streamed_response_wrapper(
            files.list,
        )
        self.retrieve_download = async_to_custom_streamed_response_wrapper(
            files.retrieve_download,
            AsyncStreamedBinaryAPIResponse,
        )
        self.retrieve_search = async_to_streamed_response_wrapper(
            files.retrieve_search,
        )
        self.spreadsheet_preview = async_to_streamed_response_wrapper(
            files.spreadsheet_preview,
        )
