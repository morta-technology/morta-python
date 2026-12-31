# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict
from typing_extensions import Literal

import httpx

from ..._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...types.table import sync_update_params, sync_sync_with_integration_params
from ..._base_client import make_request_options
from ...types.base_request_context_param import BaseRequestContextParam
from ...types.table.sync_update_response import SyncUpdateResponse
from ...types.table.sync_get_sync_info_response import SyncGetSyncInfoResponse
from ...types.table.sync_delete_integration_response import SyncDeleteIntegrationResponse
from ...types.table.sync_sync_with_integration_response import SyncSyncWithIntegrationResponse
from ...types.table.sync_retry_integration_sync_response import SyncRetryIntegrationSyncResponse

__all__ = ["SyncResource", "AsyncSyncResource"]


class SyncResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> SyncResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/morta-technology/morta-python#accessing-raw-response-data-eg-headers
        """
        return SyncResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> SyncResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/morta-technology/morta-python#with_streaming_response
        """
        return SyncResourceWithStreamingResponse(self)

    def update(
        self,
        integration_name: str,
        *,
        table_id: str,
        type: Literal[
            "hubs",
            "resources",
            "users",
            "documents",
            "workflows",
            "comments",
            "table data",
            "rfis",
            "checklists",
            "columns",
            "issues",
            "forms",
            "mail",
            "mail_attachments",
            "sheets",
            "reviews",
            "members",
            "models",
            "clashes",
            "tasks",
            "forms_headers",
            "forms_fields",
            "forms_templates",
            "tasks_headers",
            "tasks_fields",
            "tasks_changes",
            "resource_permissions",
            "workpackages",
            "inspection_plans",
            "inspection_plan_items",
            "locations",
            "attachments",
            "projects",
            "activities",
            "wbs",
            "review_documents",
            "transmittals",
            "assets",
            "companies",
            "field_issues",
            "field_areas",
            "form_messages",
            "file_rows",
            "documents_live",
            "vendors",
        ],
        context: BaseRequestContextParam | Omit = omit,
        sync_all_hubs: bool | Omit = omit,
        sync_fields: Dict[str, object] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncUpdateResponse:
        """
        Update a synced table with a specified integration.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not table_id:
            raise ValueError(f"Expected a non-empty value for `table_id` but received {table_id!r}")
        if not integration_name:
            raise ValueError(f"Expected a non-empty value for `integration_name` but received {integration_name!r}")
        return self._post(
            path_template(
                "/v1/table/{table_id}/sync/{integration_name}/update",
                table_id=table_id,
                integration_name=integration_name,
            ),
            body=maybe_transform(
                {
                    "type": type,
                    "context": context,
                    "sync_all_hubs": sync_all_hubs,
                    "sync_fields": sync_fields,
                },
                sync_update_params.SyncUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SyncUpdateResponse,
        )

    def delete_integration(
        self,
        integration_name: str,
        *,
        table_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncDeleteIntegrationResponse:
        """
        Remove a specific integration from a table.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not table_id:
            raise ValueError(f"Expected a non-empty value for `table_id` but received {table_id!r}")
        if not integration_name:
            raise ValueError(f"Expected a non-empty value for `integration_name` but received {integration_name!r}")
        return self._delete(
            path_template(
                "/v1/table/{table_id}/sync/{integration_name}", table_id=table_id, integration_name=integration_name
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SyncDeleteIntegrationResponse,
        )

    def get_sync_info(
        self,
        table_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncGetSyncInfoResponse:
        """
        Retrieve the integration sync info of a given table.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not table_id:
            raise ValueError(f"Expected a non-empty value for `table_id` but received {table_id!r}")
        return self._get(
            path_template("/v1/table/{table_id}/sync/info", table_id=table_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SyncGetSyncInfoResponse,
        )

    def retry_integration_sync(
        self,
        table_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncRetryIntegrationSyncResponse:
        """
        Retry a failed integration sync.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not table_id:
            raise ValueError(f"Expected a non-empty value for `table_id` but received {table_id!r}")
        return self._get(
            path_template("/v1/table/{table_id}/sync/manual", table_id=table_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SyncRetryIntegrationSyncResponse,
        )

    def sync_with_integration(
        self,
        integration_name: str,
        *,
        table_id: str,
        context: BaseRequestContextParam | Omit = omit,
        sync_all_hubs: bool | Omit = omit,
        sync_fields: Dict[str, object] | Omit = omit,
        type: Literal[
            "hubs",
            "resources",
            "users",
            "documents",
            "workflows",
            "comments",
            "table data",
            "rfis",
            "checklists",
            "columns",
            "issues",
            "forms",
            "mail",
            "mail_attachments",
            "sheets",
            "reviews",
            "members",
            "models",
            "clashes",
            "tasks",
            "forms_headers",
            "forms_fields",
            "forms_templates",
            "tasks_headers",
            "tasks_fields",
            "tasks_changes",
            "resource_permissions",
            "workpackages",
            "inspection_plans",
            "inspection_plan_items",
            "locations",
            "attachments",
            "projects",
            "activities",
            "wbs",
            "review_documents",
            "transmittals",
            "assets",
            "companies",
            "field_issues",
            "field_areas",
            "form_messages",
            "file_rows",
            "documents_live",
            "vendors",
        ]
        | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncSyncWithIntegrationResponse:
        """
        Sync a table with a specified integration.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not table_id:
            raise ValueError(f"Expected a non-empty value for `table_id` but received {table_id!r}")
        if not integration_name:
            raise ValueError(f"Expected a non-empty value for `integration_name` but received {integration_name!r}")
        return self._post(
            path_template(
                "/v1/table/{table_id}/sync/{integration_name}", table_id=table_id, integration_name=integration_name
            ),
            body=maybe_transform(
                {
                    "context": context,
                    "sync_all_hubs": sync_all_hubs,
                    "sync_fields": sync_fields,
                    "type": type,
                },
                sync_sync_with_integration_params.SyncSyncWithIntegrationParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SyncSyncWithIntegrationResponse,
        )


class AsyncSyncResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncSyncResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/morta-technology/morta-python#accessing-raw-response-data-eg-headers
        """
        return AsyncSyncResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncSyncResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/morta-technology/morta-python#with_streaming_response
        """
        return AsyncSyncResourceWithStreamingResponse(self)

    async def update(
        self,
        integration_name: str,
        *,
        table_id: str,
        type: Literal[
            "hubs",
            "resources",
            "users",
            "documents",
            "workflows",
            "comments",
            "table data",
            "rfis",
            "checklists",
            "columns",
            "issues",
            "forms",
            "mail",
            "mail_attachments",
            "sheets",
            "reviews",
            "members",
            "models",
            "clashes",
            "tasks",
            "forms_headers",
            "forms_fields",
            "forms_templates",
            "tasks_headers",
            "tasks_fields",
            "tasks_changes",
            "resource_permissions",
            "workpackages",
            "inspection_plans",
            "inspection_plan_items",
            "locations",
            "attachments",
            "projects",
            "activities",
            "wbs",
            "review_documents",
            "transmittals",
            "assets",
            "companies",
            "field_issues",
            "field_areas",
            "form_messages",
            "file_rows",
            "documents_live",
            "vendors",
        ],
        context: BaseRequestContextParam | Omit = omit,
        sync_all_hubs: bool | Omit = omit,
        sync_fields: Dict[str, object] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncUpdateResponse:
        """
        Update a synced table with a specified integration.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not table_id:
            raise ValueError(f"Expected a non-empty value for `table_id` but received {table_id!r}")
        if not integration_name:
            raise ValueError(f"Expected a non-empty value for `integration_name` but received {integration_name!r}")
        return await self._post(
            path_template(
                "/v1/table/{table_id}/sync/{integration_name}/update",
                table_id=table_id,
                integration_name=integration_name,
            ),
            body=await async_maybe_transform(
                {
                    "type": type,
                    "context": context,
                    "sync_all_hubs": sync_all_hubs,
                    "sync_fields": sync_fields,
                },
                sync_update_params.SyncUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SyncUpdateResponse,
        )

    async def delete_integration(
        self,
        integration_name: str,
        *,
        table_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncDeleteIntegrationResponse:
        """
        Remove a specific integration from a table.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not table_id:
            raise ValueError(f"Expected a non-empty value for `table_id` but received {table_id!r}")
        if not integration_name:
            raise ValueError(f"Expected a non-empty value for `integration_name` but received {integration_name!r}")
        return await self._delete(
            path_template(
                "/v1/table/{table_id}/sync/{integration_name}", table_id=table_id, integration_name=integration_name
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SyncDeleteIntegrationResponse,
        )

    async def get_sync_info(
        self,
        table_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncGetSyncInfoResponse:
        """
        Retrieve the integration sync info of a given table.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not table_id:
            raise ValueError(f"Expected a non-empty value for `table_id` but received {table_id!r}")
        return await self._get(
            path_template("/v1/table/{table_id}/sync/info", table_id=table_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SyncGetSyncInfoResponse,
        )

    async def retry_integration_sync(
        self,
        table_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncRetryIntegrationSyncResponse:
        """
        Retry a failed integration sync.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not table_id:
            raise ValueError(f"Expected a non-empty value for `table_id` but received {table_id!r}")
        return await self._get(
            path_template("/v1/table/{table_id}/sync/manual", table_id=table_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SyncRetryIntegrationSyncResponse,
        )

    async def sync_with_integration(
        self,
        integration_name: str,
        *,
        table_id: str,
        context: BaseRequestContextParam | Omit = omit,
        sync_all_hubs: bool | Omit = omit,
        sync_fields: Dict[str, object] | Omit = omit,
        type: Literal[
            "hubs",
            "resources",
            "users",
            "documents",
            "workflows",
            "comments",
            "table data",
            "rfis",
            "checklists",
            "columns",
            "issues",
            "forms",
            "mail",
            "mail_attachments",
            "sheets",
            "reviews",
            "members",
            "models",
            "clashes",
            "tasks",
            "forms_headers",
            "forms_fields",
            "forms_templates",
            "tasks_headers",
            "tasks_fields",
            "tasks_changes",
            "resource_permissions",
            "workpackages",
            "inspection_plans",
            "inspection_plan_items",
            "locations",
            "attachments",
            "projects",
            "activities",
            "wbs",
            "review_documents",
            "transmittals",
            "assets",
            "companies",
            "field_issues",
            "field_areas",
            "form_messages",
            "file_rows",
            "documents_live",
            "vendors",
        ]
        | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncSyncWithIntegrationResponse:
        """
        Sync a table with a specified integration.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not table_id:
            raise ValueError(f"Expected a non-empty value for `table_id` but received {table_id!r}")
        if not integration_name:
            raise ValueError(f"Expected a non-empty value for `integration_name` but received {integration_name!r}")
        return await self._post(
            path_template(
                "/v1/table/{table_id}/sync/{integration_name}", table_id=table_id, integration_name=integration_name
            ),
            body=await async_maybe_transform(
                {
                    "context": context,
                    "sync_all_hubs": sync_all_hubs,
                    "sync_fields": sync_fields,
                    "type": type,
                },
                sync_sync_with_integration_params.SyncSyncWithIntegrationParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=SyncSyncWithIntegrationResponse,
        )


class SyncResourceWithRawResponse:
    def __init__(self, sync: SyncResource) -> None:
        self._sync = sync

        self.update = to_raw_response_wrapper(
            sync.update,
        )
        self.delete_integration = to_raw_response_wrapper(
            sync.delete_integration,
        )
        self.get_sync_info = to_raw_response_wrapper(
            sync.get_sync_info,
        )
        self.retry_integration_sync = to_raw_response_wrapper(
            sync.retry_integration_sync,
        )
        self.sync_with_integration = to_raw_response_wrapper(
            sync.sync_with_integration,
        )


class AsyncSyncResourceWithRawResponse:
    def __init__(self, sync: AsyncSyncResource) -> None:
        self._sync = sync

        self.update = async_to_raw_response_wrapper(
            sync.update,
        )
        self.delete_integration = async_to_raw_response_wrapper(
            sync.delete_integration,
        )
        self.get_sync_info = async_to_raw_response_wrapper(
            sync.get_sync_info,
        )
        self.retry_integration_sync = async_to_raw_response_wrapper(
            sync.retry_integration_sync,
        )
        self.sync_with_integration = async_to_raw_response_wrapper(
            sync.sync_with_integration,
        )


class SyncResourceWithStreamingResponse:
    def __init__(self, sync: SyncResource) -> None:
        self._sync = sync

        self.update = to_streamed_response_wrapper(
            sync.update,
        )
        self.delete_integration = to_streamed_response_wrapper(
            sync.delete_integration,
        )
        self.get_sync_info = to_streamed_response_wrapper(
            sync.get_sync_info,
        )
        self.retry_integration_sync = to_streamed_response_wrapper(
            sync.retry_integration_sync,
        )
        self.sync_with_integration = to_streamed_response_wrapper(
            sync.sync_with_integration,
        )


class AsyncSyncResourceWithStreamingResponse:
    def __init__(self, sync: AsyncSyncResource) -> None:
        self._sync = sync

        self.update = async_to_streamed_response_wrapper(
            sync.update,
        )
        self.delete_integration = async_to_streamed_response_wrapper(
            sync.delete_integration,
        )
        self.get_sync_info = async_to_streamed_response_wrapper(
            sync.get_sync_info,
        )
        self.retry_integration_sync = async_to_streamed_response_wrapper(
            sync.retry_integration_sync,
        )
        self.sync_with_integration = async_to_streamed_response_wrapper(
            sync.sync_with_integration,
        )
