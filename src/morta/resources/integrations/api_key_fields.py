# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import httpx

from ..._types import Body, Query, Headers, NoneType, NotGiven, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..._base_client import make_request_options
from ...types.integrations import api_key_field_retrieve_options_params

__all__ = ["APIKeyFieldsResource", "AsyncAPIKeyFieldsResource"]


class APIKeyFieldsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> APIKeyFieldsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/morta-technology/morta-python#accessing-raw-response-data-eg-headers
        """
        return APIKeyFieldsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> APIKeyFieldsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/morta-technology/morta-python#with_streaming_response
        """
        return APIKeyFieldsResourceWithStreamingResponse(self)

    def retrieve_options(
        self,
        field_key: str,
        *,
        provider: str,
        value: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Lists what can be ticked in a connect field (e.g.

        ProjectWise repositories),
        loaded for the value typed in the field it depends on (e.g. the server's URL).
        Some options may start ticked.

        Args:
          value: The value typed in the field the options are loaded for.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not provider:
            raise ValueError(f"Expected a non-empty value for `provider` but received {provider!r}")
        if not field_key:
            raise ValueError(f"Expected a non-empty value for `field_key` but received {field_key!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._get(
            path_template(
                "/v1/integrations/{provider}/api-key-fields/{field_key}/options", provider=provider, field_key=field_key
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {"value": value}, api_key_field_retrieve_options_params.APIKeyFieldRetrieveOptionsParams
                ),
            ),
            cast_to=NoneType,
        )


class AsyncAPIKeyFieldsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncAPIKeyFieldsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/morta-technology/morta-python#accessing-raw-response-data-eg-headers
        """
        return AsyncAPIKeyFieldsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncAPIKeyFieldsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/morta-technology/morta-python#with_streaming_response
        """
        return AsyncAPIKeyFieldsResourceWithStreamingResponse(self)

    async def retrieve_options(
        self,
        field_key: str,
        *,
        provider: str,
        value: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """Lists what can be ticked in a connect field (e.g.

        ProjectWise repositories),
        loaded for the value typed in the field it depends on (e.g. the server's URL).
        Some options may start ticked.

        Args:
          value: The value typed in the field the options are loaded for.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not provider:
            raise ValueError(f"Expected a non-empty value for `provider` but received {provider!r}")
        if not field_key:
            raise ValueError(f"Expected a non-empty value for `field_key` but received {field_key!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._get(
            path_template(
                "/v1/integrations/{provider}/api-key-fields/{field_key}/options", provider=provider, field_key=field_key
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"value": value}, api_key_field_retrieve_options_params.APIKeyFieldRetrieveOptionsParams
                ),
            ),
            cast_to=NoneType,
        )


class APIKeyFieldsResourceWithRawResponse:
    def __init__(self, api_key_fields: APIKeyFieldsResource) -> None:
        self._api_key_fields = api_key_fields

        self.retrieve_options = to_raw_response_wrapper(
            api_key_fields.retrieve_options,
        )


class AsyncAPIKeyFieldsResourceWithRawResponse:
    def __init__(self, api_key_fields: AsyncAPIKeyFieldsResource) -> None:
        self._api_key_fields = api_key_fields

        self.retrieve_options = async_to_raw_response_wrapper(
            api_key_fields.retrieve_options,
        )


class APIKeyFieldsResourceWithStreamingResponse:
    def __init__(self, api_key_fields: APIKeyFieldsResource) -> None:
        self._api_key_fields = api_key_fields

        self.retrieve_options = to_streamed_response_wrapper(
            api_key_fields.retrieve_options,
        )


class AsyncAPIKeyFieldsResourceWithStreamingResponse:
    def __init__(self, api_key_fields: AsyncAPIKeyFieldsResource) -> None:
        self._api_key_fields = api_key_fields

        self.retrieve_options = async_to_streamed_response_wrapper(
            api_key_fields.retrieve_options,
        )
