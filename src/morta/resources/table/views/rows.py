# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable, Optional

import httpx

from ...._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from ...._utils import path_template, maybe_transform, async_maybe_transform
from ...._compat import cached_property
from ...._resource import SyncAPIResource, AsyncAPIResource
from ...._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...._base_client import make_request_options
from ....types.table.views import (
    row_add_params,
    row_list_params,
    row_delete_params,
    row_update_params,
    row_upsert_params,
)
from ....types.base_request_context_param import BaseRequestContextParam
from ....types.table.table_row_action_param import TableRowActionParam
from ....types.table.views.row_add_response import RowAddResponse
from ....types.table.preview_table_row_param import PreviewTableRowParam
from ....types.table.views.row_list_response import RowListResponse
from ....types.table.views.row_delete_response import RowDeleteResponse
from ....types.table.views.row_update_response import RowUpdateResponse
from ....types.table.views.row_upsert_response import RowUpsertResponse

__all__ = ["RowsResource", "AsyncRowsResource"]


class RowsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> RowsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/morta-technology/morta-python#accessing-raw-response-data-eg-headers
        """
        return RowsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> RowsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/morta-technology/morta-python#with_streaming_response
        """
        return RowsResourceWithStreamingResponse(self)

    def update(
        self,
        view_id: str,
        *,
        rows: Iterable[row_update_params.Row],
        context: BaseRequestContextParam | Omit = omit,
        next_row_public_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> RowUpdateResponse:
        """
        Update existing rows in a specified table view.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not view_id:
            raise ValueError(f"Expected a non-empty value for `view_id` but received {view_id!r}")
        return self._put(
            path_template("/v1/table/views/{view_id}/rows", view_id=view_id),
            body=maybe_transform(
                {
                    "rows": rows,
                    "context": context,
                    "next_row_public_id": next_row_public_id,
                },
                row_update_params.RowUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=RowUpdateResponse,
        )

    def list(
        self,
        view_id: str,
        *,
        alphabetical_column_sort: bool | Omit = omit,
        filter: SequenceNotStr[str] | Omit = omit,
        include_total: bool | Omit = omit,
        page: int | Omit = omit,
        size: int | Omit = omit,
        sort: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> RowListResponse:
        """
        Retrieve the actual data for a specific table view.

        Args:
          alphabetical_column_sort: If true, columns in row data are sorted alphabetically otherwise columns in row
              data follows their order in the view.

          filter: URL encoded JSON string of filter criteria (e.g.
              'filter=%7B%22columnName%22%3A%22Price%22%2C%22value%22%3A%22100%22%2C%22filterType%22%3A%22gt%22%7D')

          include_total: Set to false to skip counting the matching rows. The response's total is then
              null, and the request is faster on a large table.

          page: Page number for pagination.

          size: Number of items per page for pagination.

          sort: Sort the results by a field, this parameter takes the form
              `ColumnName:SortDirection`, for example to sort by price ascending
              `sort=Price:asc`. Sort direction can be either `asc` or `desc`. You can pass
              multiple sort parameters to add secondary and tertiary sorts etc., the sort will
              be applied in the order of the query string.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not view_id:
            raise ValueError(f"Expected a non-empty value for `view_id` but received {view_id!r}")
        return self._get(
            path_template("/v1/table/views/{view_id}/rows", view_id=view_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "alphabetical_column_sort": alphabetical_column_sort,
                        "filter": filter,
                        "include_total": include_total,
                        "page": page,
                        "size": size,
                        "sort": sort,
                    },
                    row_list_params.RowListParams,
                ),
            ),
            cast_to=RowListResponse,
        )

    def delete(
        self,
        view_id: str,
        *,
        row_ids: SequenceNotStr[str],
        context: BaseRequestContextParam | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> RowDeleteResponse:
        """
        Delete specific rows from a table view based on row IDs.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not view_id:
            raise ValueError(f"Expected a non-empty value for `view_id` but received {view_id!r}")
        return self._delete(
            path_template("/v1/table/views/{view_id}/rows", view_id=view_id),
            body=maybe_transform(
                {
                    "row_ids": row_ids,
                    "context": context,
                },
                row_delete_params.RowDeleteParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=RowDeleteResponse,
        )

    def add(
        self,
        view_id: str,
        *,
        rows: Iterable[TableRowActionParam],
        context: BaseRequestContextParam | Omit = omit,
        next_row_public_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> RowAddResponse:
        """
        Insert new rows at the end of the specified table view.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not view_id:
            raise ValueError(f"Expected a non-empty value for `view_id` but received {view_id!r}")
        return self._post(
            path_template("/v1/table/views/{view_id}/rows", view_id=view_id),
            body=maybe_transform(
                {
                    "rows": rows,
                    "context": context,
                    "next_row_public_id": next_row_public_id,
                },
                row_add_params.RowAddParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=RowAddResponse,
        )

    def upsert(
        self,
        view_id: str,
        *,
        rows: Iterable[PreviewTableRowParam],
        upsert_column_name: str,
        context: BaseRequestContextParam | Omit = omit,
        next_row_public_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> RowUpsertResponse:
        """
        Upsert (add or update) rows in a table view based on a specified column.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not view_id:
            raise ValueError(f"Expected a non-empty value for `view_id` but received {view_id!r}")
        return self._post(
            path_template("/v1/table/views/{view_id}/rows/upsert", view_id=view_id),
            body=maybe_transform(
                {
                    "rows": rows,
                    "upsert_column_name": upsert_column_name,
                    "context": context,
                    "next_row_public_id": next_row_public_id,
                },
                row_upsert_params.RowUpsertParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=RowUpsertResponse,
        )


class AsyncRowsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncRowsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/morta-technology/morta-python#accessing-raw-response-data-eg-headers
        """
        return AsyncRowsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncRowsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/morta-technology/morta-python#with_streaming_response
        """
        return AsyncRowsResourceWithStreamingResponse(self)

    async def update(
        self,
        view_id: str,
        *,
        rows: Iterable[row_update_params.Row],
        context: BaseRequestContextParam | Omit = omit,
        next_row_public_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> RowUpdateResponse:
        """
        Update existing rows in a specified table view.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not view_id:
            raise ValueError(f"Expected a non-empty value for `view_id` but received {view_id!r}")
        return await self._put(
            path_template("/v1/table/views/{view_id}/rows", view_id=view_id),
            body=await async_maybe_transform(
                {
                    "rows": rows,
                    "context": context,
                    "next_row_public_id": next_row_public_id,
                },
                row_update_params.RowUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=RowUpdateResponse,
        )

    async def list(
        self,
        view_id: str,
        *,
        alphabetical_column_sort: bool | Omit = omit,
        filter: SequenceNotStr[str] | Omit = omit,
        include_total: bool | Omit = omit,
        page: int | Omit = omit,
        size: int | Omit = omit,
        sort: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> RowListResponse:
        """
        Retrieve the actual data for a specific table view.

        Args:
          alphabetical_column_sort: If true, columns in row data are sorted alphabetically otherwise columns in row
              data follows their order in the view.

          filter: URL encoded JSON string of filter criteria (e.g.
              'filter=%7B%22columnName%22%3A%22Price%22%2C%22value%22%3A%22100%22%2C%22filterType%22%3A%22gt%22%7D')

          include_total: Set to false to skip counting the matching rows. The response's total is then
              null, and the request is faster on a large table.

          page: Page number for pagination.

          size: Number of items per page for pagination.

          sort: Sort the results by a field, this parameter takes the form
              `ColumnName:SortDirection`, for example to sort by price ascending
              `sort=Price:asc`. Sort direction can be either `asc` or `desc`. You can pass
              multiple sort parameters to add secondary and tertiary sorts etc., the sort will
              be applied in the order of the query string.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not view_id:
            raise ValueError(f"Expected a non-empty value for `view_id` but received {view_id!r}")
        return await self._get(
            path_template("/v1/table/views/{view_id}/rows", view_id=view_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "alphabetical_column_sort": alphabetical_column_sort,
                        "filter": filter,
                        "include_total": include_total,
                        "page": page,
                        "size": size,
                        "sort": sort,
                    },
                    row_list_params.RowListParams,
                ),
            ),
            cast_to=RowListResponse,
        )

    async def delete(
        self,
        view_id: str,
        *,
        row_ids: SequenceNotStr[str],
        context: BaseRequestContextParam | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> RowDeleteResponse:
        """
        Delete specific rows from a table view based on row IDs.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not view_id:
            raise ValueError(f"Expected a non-empty value for `view_id` but received {view_id!r}")
        return await self._delete(
            path_template("/v1/table/views/{view_id}/rows", view_id=view_id),
            body=await async_maybe_transform(
                {
                    "row_ids": row_ids,
                    "context": context,
                },
                row_delete_params.RowDeleteParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=RowDeleteResponse,
        )

    async def add(
        self,
        view_id: str,
        *,
        rows: Iterable[TableRowActionParam],
        context: BaseRequestContextParam | Omit = omit,
        next_row_public_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> RowAddResponse:
        """
        Insert new rows at the end of the specified table view.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not view_id:
            raise ValueError(f"Expected a non-empty value for `view_id` but received {view_id!r}")
        return await self._post(
            path_template("/v1/table/views/{view_id}/rows", view_id=view_id),
            body=await async_maybe_transform(
                {
                    "rows": rows,
                    "context": context,
                    "next_row_public_id": next_row_public_id,
                },
                row_add_params.RowAddParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=RowAddResponse,
        )

    async def upsert(
        self,
        view_id: str,
        *,
        rows: Iterable[PreviewTableRowParam],
        upsert_column_name: str,
        context: BaseRequestContextParam | Omit = omit,
        next_row_public_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> RowUpsertResponse:
        """
        Upsert (add or update) rows in a table view based on a specified column.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not view_id:
            raise ValueError(f"Expected a non-empty value for `view_id` but received {view_id!r}")
        return await self._post(
            path_template("/v1/table/views/{view_id}/rows/upsert", view_id=view_id),
            body=await async_maybe_transform(
                {
                    "rows": rows,
                    "upsert_column_name": upsert_column_name,
                    "context": context,
                    "next_row_public_id": next_row_public_id,
                },
                row_upsert_params.RowUpsertParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=RowUpsertResponse,
        )


class RowsResourceWithRawResponse:
    def __init__(self, rows: RowsResource) -> None:
        self._rows = rows

        self.update = to_raw_response_wrapper(
            rows.update,
        )
        self.list = to_raw_response_wrapper(
            rows.list,
        )
        self.delete = to_raw_response_wrapper(
            rows.delete,
        )
        self.add = to_raw_response_wrapper(
            rows.add,
        )
        self.upsert = to_raw_response_wrapper(
            rows.upsert,
        )


class AsyncRowsResourceWithRawResponse:
    def __init__(self, rows: AsyncRowsResource) -> None:
        self._rows = rows

        self.update = async_to_raw_response_wrapper(
            rows.update,
        )
        self.list = async_to_raw_response_wrapper(
            rows.list,
        )
        self.delete = async_to_raw_response_wrapper(
            rows.delete,
        )
        self.add = async_to_raw_response_wrapper(
            rows.add,
        )
        self.upsert = async_to_raw_response_wrapper(
            rows.upsert,
        )


class RowsResourceWithStreamingResponse:
    def __init__(self, rows: RowsResource) -> None:
        self._rows = rows

        self.update = to_streamed_response_wrapper(
            rows.update,
        )
        self.list = to_streamed_response_wrapper(
            rows.list,
        )
        self.delete = to_streamed_response_wrapper(
            rows.delete,
        )
        self.add = to_streamed_response_wrapper(
            rows.add,
        )
        self.upsert = to_streamed_response_wrapper(
            rows.upsert,
        )


class AsyncRowsResourceWithStreamingResponse:
    def __init__(self, rows: AsyncRowsResource) -> None:
        self._rows = rows

        self.update = async_to_streamed_response_wrapper(
            rows.update,
        )
        self.list = async_to_streamed_response_wrapper(
            rows.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            rows.delete,
        )
        self.add = async_to_streamed_response_wrapper(
            rows.add,
        )
        self.upsert = async_to_streamed_response_wrapper(
            rows.upsert,
        )
