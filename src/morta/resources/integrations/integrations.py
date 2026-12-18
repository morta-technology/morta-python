# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Optional
from typing_extensions import Literal

import httpx

from .files import (
    FilesResource,
    AsyncFilesResource,
    FilesResourceWithRawResponse,
    AsyncFilesResourceWithRawResponse,
    FilesResourceWithStreamingResponse,
    AsyncFilesResourceWithStreamingResponse,
)
from .fields import (
    FieldsResource,
    AsyncFieldsResource,
    FieldsResourceWithRawResponse,
    AsyncFieldsResourceWithRawResponse,
    FieldsResourceWithStreamingResponse,
    AsyncFieldsResourceWithStreamingResponse,
)
from ...types import (
    integration_create_passthrough_params,
    integration_create_passthrough_download_params,
)
from ..._types import Body, Omit, Query, Headers, NoneType, NotGiven, omit, not_given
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
from .api_key_fields import (
    APIKeyFieldsResource,
    AsyncAPIKeyFieldsResource,
    APIKeyFieldsResourceWithRawResponse,
    AsyncAPIKeyFieldsResourceWithRawResponse,
    APIKeyFieldsResourceWithStreamingResponse,
    AsyncAPIKeyFieldsResourceWithStreamingResponse,
)
from ...types.base_request_context_param import BaseRequestContextParam
from ...types.integration_create_passthrough_response import IntegrationCreatePassthroughResponse

__all__ = ["IntegrationsResource", "AsyncIntegrationsResource"]


class IntegrationsResource(SyncAPIResource):
    @cached_property
    def fields(self) -> FieldsResource:
        return FieldsResource(self._client)

    @cached_property
    def api_key_fields(self) -> APIKeyFieldsResource:
        return APIKeyFieldsResource(self._client)

    @cached_property
    def files(self) -> FilesResource:
        return FilesResource(self._client)

    @cached_property
    def with_raw_response(self) -> IntegrationsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/morta-technology/morta-python#accessing-raw-response-data-eg-headers
        """
        return IntegrationsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> IntegrationsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/morta-technology/morta-python#with_streaming_response
        """
        return IntegrationsResourceWithStreamingResponse(self)

    def update(
        self,
        subscription_id: str,
        *,
        provider: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """The address a provider (e.g.

        Egnyte) calls when something changes in data that a
        webhook-driven sync covers. Each subscribed table has its own address. There is
        no session: the callback carries the subscription's secret (as a signature of
        the body, or a header, as the provider does it), which is checked here. A
        verified event is queued and applied to the table in the background. A callback
        for a subscription that has ended is acknowledged and dropped, so the provider
        doesn't keep retrying it.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not provider:
            raise ValueError(f"Expected a non-empty value for `provider` but received {provider!r}")
        if not subscription_id:
            raise ValueError(f"Expected a non-empty value for `subscription_id` but received {subscription_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._post(
            path_template(
                "/v1/integrations/{provider}/events/{subscription_id}",
                provider=provider,
                subscription_id=subscription_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    def create_passthrough(
        self,
        *,
        method: Literal["GET", "PUT", "POST", "DELETE", "PATCH"],
        path: str,
        source_system: Literal[
            "viewpoint",
            "aconex",
            "autodesk",
            "procore",
            "revizto",
            "morta",
            "asite",
            "sharepoint",
            "asta",
            "dalux",
            "viewpointfieldview",
            "primavera_p6",
            "projectwise",
            "egnyte",
            "bimcollab",
        ],
        context: BaseRequestContextParam | Omit = omit,
        data: object | Omit = omit,
        data_encoding: Optional[Literal["base64"]] | Omit = omit,
        headers: Optional[Dict[str, object]] | Omit = omit,
        on_behalf_user_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IntegrationCreatePassthroughResponse:
        """Make a passthrough API call to an external source system.

        To send a file (a PDF,
        an image), give its contents in `data` as base64 and set `dataEncoding` to
        `base64`: the provider receives the decoded bytes.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/v1/integrations/passthrough",
            body=maybe_transform(
                {
                    "method": method,
                    "path": path,
                    "source_system": source_system,
                    "context": context,
                    "data": data,
                    "data_encoding": data_encoding,
                    "headers": headers,
                    "on_behalf_user_id": on_behalf_user_id,
                },
                integration_create_passthrough_params.IntegrationCreatePassthroughParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IntegrationCreatePassthroughResponse,
        )

    def create_passthrough_download(
        self,
        *,
        method: Literal["GET", "PUT", "POST", "DELETE", "PATCH"],
        path: str,
        source_system: Literal[
            "viewpoint",
            "aconex",
            "autodesk",
            "procore",
            "revizto",
            "morta",
            "asite",
            "sharepoint",
            "asta",
            "dalux",
            "viewpointfieldview",
            "primavera_p6",
            "projectwise",
            "egnyte",
            "bimcollab",
        ],
        context: BaseRequestContextParam | Omit = omit,
        data: object | Omit = omit,
        data_encoding: Optional[Literal["base64"]] | Omit = omit,
        headers: Optional[Dict[str, object]] | Omit = omit,
        on_behalf_user_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BinaryAPIResponse:
        """
        Make a passthrough API call to an external source system for downloading files.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {"Accept": "application/octet-stream", **(extra_headers or {})}
        return self._post(
            "/v1/integrations/passthrough-download",
            body=maybe_transform(
                {
                    "method": method,
                    "path": path,
                    "source_system": source_system,
                    "context": context,
                    "data": data,
                    "data_encoding": data_encoding,
                    "headers": headers,
                    "on_behalf_user_id": on_behalf_user_id,
                },
                integration_create_passthrough_download_params.IntegrationCreatePassthroughDownloadParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=BinaryAPIResponse,
        )

    def save_api_key(
        self,
        integration_name: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Validates and stores API key credentials for non-OAuth providers.

        Makes a test
        call to verify the credentials before saving.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not integration_name:
            raise ValueError(f"Expected a non-empty value for `integration_name` but received {integration_name!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._post(
            path_template("/v1/integrations/{integration_name}/save-api-key", integration_name=integration_name),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class AsyncIntegrationsResource(AsyncAPIResource):
    @cached_property
    def fields(self) -> AsyncFieldsResource:
        return AsyncFieldsResource(self._client)

    @cached_property
    def api_key_fields(self) -> AsyncAPIKeyFieldsResource:
        return AsyncAPIKeyFieldsResource(self._client)

    @cached_property
    def files(self) -> AsyncFilesResource:
        return AsyncFilesResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncIntegrationsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/morta-technology/morta-python#accessing-raw-response-data-eg-headers
        """
        return AsyncIntegrationsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncIntegrationsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/morta-technology/morta-python#with_streaming_response
        """
        return AsyncIntegrationsResourceWithStreamingResponse(self)

    async def update(
        self,
        subscription_id: str,
        *,
        provider: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """The address a provider (e.g.

        Egnyte) calls when something changes in data that a
        webhook-driven sync covers. Each subscribed table has its own address. There is
        no session: the callback carries the subscription's secret (as a signature of
        the body, or a header, as the provider does it), which is checked here. A
        verified event is queued and applied to the table in the background. A callback
        for a subscription that has ended is acknowledged and dropped, so the provider
        doesn't keep retrying it.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not provider:
            raise ValueError(f"Expected a non-empty value for `provider` but received {provider!r}")
        if not subscription_id:
            raise ValueError(f"Expected a non-empty value for `subscription_id` but received {subscription_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._post(
            path_template(
                "/v1/integrations/{provider}/events/{subscription_id}",
                provider=provider,
                subscription_id=subscription_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    async def create_passthrough(
        self,
        *,
        method: Literal["GET", "PUT", "POST", "DELETE", "PATCH"],
        path: str,
        source_system: Literal[
            "viewpoint",
            "aconex",
            "autodesk",
            "procore",
            "revizto",
            "morta",
            "asite",
            "sharepoint",
            "asta",
            "dalux",
            "viewpointfieldview",
            "primavera_p6",
            "projectwise",
            "egnyte",
            "bimcollab",
        ],
        context: BaseRequestContextParam | Omit = omit,
        data: object | Omit = omit,
        data_encoding: Optional[Literal["base64"]] | Omit = omit,
        headers: Optional[Dict[str, object]] | Omit = omit,
        on_behalf_user_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> IntegrationCreatePassthroughResponse:
        """Make a passthrough API call to an external source system.

        To send a file (a PDF,
        an image), give its contents in `data` as base64 and set `dataEncoding` to
        `base64`: the provider receives the decoded bytes.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/v1/integrations/passthrough",
            body=await async_maybe_transform(
                {
                    "method": method,
                    "path": path,
                    "source_system": source_system,
                    "context": context,
                    "data": data,
                    "data_encoding": data_encoding,
                    "headers": headers,
                    "on_behalf_user_id": on_behalf_user_id,
                },
                integration_create_passthrough_params.IntegrationCreatePassthroughParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=IntegrationCreatePassthroughResponse,
        )

    async def create_passthrough_download(
        self,
        *,
        method: Literal["GET", "PUT", "POST", "DELETE", "PATCH"],
        path: str,
        source_system: Literal[
            "viewpoint",
            "aconex",
            "autodesk",
            "procore",
            "revizto",
            "morta",
            "asite",
            "sharepoint",
            "asta",
            "dalux",
            "viewpointfieldview",
            "primavera_p6",
            "projectwise",
            "egnyte",
            "bimcollab",
        ],
        context: BaseRequestContextParam | Omit = omit,
        data: object | Omit = omit,
        data_encoding: Optional[Literal["base64"]] | Omit = omit,
        headers: Optional[Dict[str, object]] | Omit = omit,
        on_behalf_user_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncBinaryAPIResponse:
        """
        Make a passthrough API call to an external source system for downloading files.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {"Accept": "application/octet-stream", **(extra_headers or {})}
        return await self._post(
            "/v1/integrations/passthrough-download",
            body=await async_maybe_transform(
                {
                    "method": method,
                    "path": path,
                    "source_system": source_system,
                    "context": context,
                    "data": data,
                    "data_encoding": data_encoding,
                    "headers": headers,
                    "on_behalf_user_id": on_behalf_user_id,
                },
                integration_create_passthrough_download_params.IntegrationCreatePassthroughDownloadParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AsyncBinaryAPIResponse,
        )

    async def save_api_key(
        self,
        integration_name: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Validates and stores API key credentials for non-OAuth providers.

        Makes a test
        call to verify the credentials before saving.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not integration_name:
            raise ValueError(f"Expected a non-empty value for `integration_name` but received {integration_name!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._post(
            path_template("/v1/integrations/{integration_name}/save-api-key", integration_name=integration_name),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class IntegrationsResourceWithRawResponse:
    def __init__(self, integrations: IntegrationsResource) -> None:
        self._integrations = integrations

        self.update = to_raw_response_wrapper(
            integrations.update,
        )
        self.create_passthrough = to_raw_response_wrapper(
            integrations.create_passthrough,
        )
        self.create_passthrough_download = to_custom_raw_response_wrapper(
            integrations.create_passthrough_download,
            BinaryAPIResponse,
        )
        self.save_api_key = to_raw_response_wrapper(
            integrations.save_api_key,
        )

    @cached_property
    def fields(self) -> FieldsResourceWithRawResponse:
        return FieldsResourceWithRawResponse(self._integrations.fields)

    @cached_property
    def api_key_fields(self) -> APIKeyFieldsResourceWithRawResponse:
        return APIKeyFieldsResourceWithRawResponse(self._integrations.api_key_fields)

    @cached_property
    def files(self) -> FilesResourceWithRawResponse:
        return FilesResourceWithRawResponse(self._integrations.files)


class AsyncIntegrationsResourceWithRawResponse:
    def __init__(self, integrations: AsyncIntegrationsResource) -> None:
        self._integrations = integrations

        self.update = async_to_raw_response_wrapper(
            integrations.update,
        )
        self.create_passthrough = async_to_raw_response_wrapper(
            integrations.create_passthrough,
        )
        self.create_passthrough_download = async_to_custom_raw_response_wrapper(
            integrations.create_passthrough_download,
            AsyncBinaryAPIResponse,
        )
        self.save_api_key = async_to_raw_response_wrapper(
            integrations.save_api_key,
        )

    @cached_property
    def fields(self) -> AsyncFieldsResourceWithRawResponse:
        return AsyncFieldsResourceWithRawResponse(self._integrations.fields)

    @cached_property
    def api_key_fields(self) -> AsyncAPIKeyFieldsResourceWithRawResponse:
        return AsyncAPIKeyFieldsResourceWithRawResponse(self._integrations.api_key_fields)

    @cached_property
    def files(self) -> AsyncFilesResourceWithRawResponse:
        return AsyncFilesResourceWithRawResponse(self._integrations.files)


class IntegrationsResourceWithStreamingResponse:
    def __init__(self, integrations: IntegrationsResource) -> None:
        self._integrations = integrations

        self.update = to_streamed_response_wrapper(
            integrations.update,
        )
        self.create_passthrough = to_streamed_response_wrapper(
            integrations.create_passthrough,
        )
        self.create_passthrough_download = to_custom_streamed_response_wrapper(
            integrations.create_passthrough_download,
            StreamedBinaryAPIResponse,
        )
        self.save_api_key = to_streamed_response_wrapper(
            integrations.save_api_key,
        )

    @cached_property
    def fields(self) -> FieldsResourceWithStreamingResponse:
        return FieldsResourceWithStreamingResponse(self._integrations.fields)

    @cached_property
    def api_key_fields(self) -> APIKeyFieldsResourceWithStreamingResponse:
        return APIKeyFieldsResourceWithStreamingResponse(self._integrations.api_key_fields)

    @cached_property
    def files(self) -> FilesResourceWithStreamingResponse:
        return FilesResourceWithStreamingResponse(self._integrations.files)


class AsyncIntegrationsResourceWithStreamingResponse:
    def __init__(self, integrations: AsyncIntegrationsResource) -> None:
        self._integrations = integrations

        self.update = async_to_streamed_response_wrapper(
            integrations.update,
        )
        self.create_passthrough = async_to_streamed_response_wrapper(
            integrations.create_passthrough,
        )
        self.create_passthrough_download = async_to_custom_streamed_response_wrapper(
            integrations.create_passthrough_download,
            AsyncStreamedBinaryAPIResponse,
        )
        self.save_api_key = async_to_streamed_response_wrapper(
            integrations.save_api_key,
        )

    @cached_property
    def fields(self) -> AsyncFieldsResourceWithStreamingResponse:
        return AsyncFieldsResourceWithStreamingResponse(self._integrations.fields)

    @cached_property
    def api_key_fields(self) -> AsyncAPIKeyFieldsResourceWithStreamingResponse:
        return AsyncAPIKeyFieldsResourceWithStreamingResponse(self._integrations.api_key_fields)

    @cached_property
    def files(self) -> AsyncFilesResourceWithStreamingResponse:
        return AsyncFilesResourceWithStreamingResponse(self._integrations.files)
