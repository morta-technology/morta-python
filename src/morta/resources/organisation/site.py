# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable, Optional

import httpx

from ..._types import Body, Omit, Query, Headers, NoneType, NotGiven, omit, not_given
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
from ...types.organisation import site_create_params, site_update_params
from ...types.organisation.site import Site
from ...types.create_organisation_user_param import CreateOrganisationUserParam

__all__ = ["SiteResource", "AsyncSiteResource"]


class SiteResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> SiteResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/morta-technology/morta-python#accessing-raw-response-data-eg-headers
        """
        return SiteResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> SiteResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/morta-technology/morta-python#with_streaming_response
        """
        return SiteResourceWithStreamingResponse(self)

    def create(
        self,
        organisation_public_id: str,
        *,
        team_id: str,
        name: str | Omit = omit,
        users: Iterable[CreateOrganisationUserParam] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Site:
        """
        Create a new site under the specified organisation.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not organisation_public_id:
            raise ValueError(
                f"Expected a non-empty value for `organisation_public_id` but received {organisation_public_id!r}"
            )
        return self._post(
            path_template(
                "/v1/organisation/{organisation_public_id}/site", organisation_public_id=organisation_public_id
            ),
            body=maybe_transform(
                {
                    "team_id": team_id,
                    "name": name,
                    "users": users,
                },
                site_create_params.SiteCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Site,
        )

    def retrieve(
        self,
        site_public_id: str,
        *,
        organisation_public_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Site:
        """
        Retrieve details of a specific organisation site by its public ID.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not organisation_public_id:
            raise ValueError(
                f"Expected a non-empty value for `organisation_public_id` but received {organisation_public_id!r}"
            )
        if not site_public_id:
            raise ValueError(f"Expected a non-empty value for `site_public_id` but received {site_public_id!r}")
        return self._get(
            path_template(
                "/v1/organisation/{organisation_public_id}/site/{site_public_id}",
                organisation_public_id=organisation_public_id,
                site_public_id=site_public_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Site,
        )

    def update(
        self,
        site_public_id: str,
        *,
        organisation_public_id: str,
        name: str | Omit = omit,
        team_id: Optional[str] | Omit = omit,
        users: Iterable[CreateOrganisationUserParam] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Site:
        """
        Update details of a specific organisation site by its public ID.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not organisation_public_id:
            raise ValueError(
                f"Expected a non-empty value for `organisation_public_id` but received {organisation_public_id!r}"
            )
        if not site_public_id:
            raise ValueError(f"Expected a non-empty value for `site_public_id` but received {site_public_id!r}")
        return self._put(
            path_template(
                "/v1/organisation/{organisation_public_id}/site/{site_public_id}",
                organisation_public_id=organisation_public_id,
                site_public_id=site_public_id,
            ),
            body=maybe_transform(
                {
                    "name": name,
                    "team_id": team_id,
                    "users": users,
                },
                site_update_params.SiteUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Site,
        )

    def delete(
        self,
        site_public_id: str,
        *,
        organisation_public_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Delete a specific organisation site by its public ID.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not organisation_public_id:
            raise ValueError(
                f"Expected a non-empty value for `organisation_public_id` but received {organisation_public_id!r}"
            )
        if not site_public_id:
            raise ValueError(f"Expected a non-empty value for `site_public_id` but received {site_public_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template(
                "/v1/organisation/{organisation_public_id}/site/{site_public_id}",
                organisation_public_id=organisation_public_id,
                site_public_id=site_public_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    def retrieve_limited_api_keys(
        self,
        site_public_id: str,
        *,
        organisation_public_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        `count`: the API keys, whoever owns them, limited to the site, and `owners`:
        whose they are, by name. `organisationKeys`: the organisations whose own keys
        are among them and that the caller is an Organisation Admin of, by `publicId`
        and `name`, so the dialog can link to their API Keys pages. A site that keys are
        limited to can't be deleted, so the delete dialog says so first. For the
        organisation's Organisation Admins and the site's Team Managers.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not organisation_public_id:
            raise ValueError(
                f"Expected a non-empty value for `organisation_public_id` but received {organisation_public_id!r}"
            )
        if not site_public_id:
            raise ValueError(f"Expected a non-empty value for `site_public_id` but received {site_public_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._get(
            path_template(
                "/v1/organisation/{organisation_public_id}/site/{site_public_id}/limited-api-keys",
                organisation_public_id=organisation_public_id,
                site_public_id=site_public_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class AsyncSiteResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncSiteResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/morta-technology/morta-python#accessing-raw-response-data-eg-headers
        """
        return AsyncSiteResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncSiteResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/morta-technology/morta-python#with_streaming_response
        """
        return AsyncSiteResourceWithStreamingResponse(self)

    async def create(
        self,
        organisation_public_id: str,
        *,
        team_id: str,
        name: str | Omit = omit,
        users: Iterable[CreateOrganisationUserParam] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Site:
        """
        Create a new site under the specified organisation.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not organisation_public_id:
            raise ValueError(
                f"Expected a non-empty value for `organisation_public_id` but received {organisation_public_id!r}"
            )
        return await self._post(
            path_template(
                "/v1/organisation/{organisation_public_id}/site", organisation_public_id=organisation_public_id
            ),
            body=await async_maybe_transform(
                {
                    "team_id": team_id,
                    "name": name,
                    "users": users,
                },
                site_create_params.SiteCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Site,
        )

    async def retrieve(
        self,
        site_public_id: str,
        *,
        organisation_public_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Site:
        """
        Retrieve details of a specific organisation site by its public ID.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not organisation_public_id:
            raise ValueError(
                f"Expected a non-empty value for `organisation_public_id` but received {organisation_public_id!r}"
            )
        if not site_public_id:
            raise ValueError(f"Expected a non-empty value for `site_public_id` but received {site_public_id!r}")
        return await self._get(
            path_template(
                "/v1/organisation/{organisation_public_id}/site/{site_public_id}",
                organisation_public_id=organisation_public_id,
                site_public_id=site_public_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Site,
        )

    async def update(
        self,
        site_public_id: str,
        *,
        organisation_public_id: str,
        name: str | Omit = omit,
        team_id: Optional[str] | Omit = omit,
        users: Iterable[CreateOrganisationUserParam] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Site:
        """
        Update details of a specific organisation site by its public ID.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not organisation_public_id:
            raise ValueError(
                f"Expected a non-empty value for `organisation_public_id` but received {organisation_public_id!r}"
            )
        if not site_public_id:
            raise ValueError(f"Expected a non-empty value for `site_public_id` but received {site_public_id!r}")
        return await self._put(
            path_template(
                "/v1/organisation/{organisation_public_id}/site/{site_public_id}",
                organisation_public_id=organisation_public_id,
                site_public_id=site_public_id,
            ),
            body=await async_maybe_transform(
                {
                    "name": name,
                    "team_id": team_id,
                    "users": users,
                },
                site_update_params.SiteUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Site,
        )

    async def delete(
        self,
        site_public_id: str,
        *,
        organisation_public_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Delete a specific organisation site by its public ID.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not organisation_public_id:
            raise ValueError(
                f"Expected a non-empty value for `organisation_public_id` but received {organisation_public_id!r}"
            )
        if not site_public_id:
            raise ValueError(f"Expected a non-empty value for `site_public_id` but received {site_public_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template(
                "/v1/organisation/{organisation_public_id}/site/{site_public_id}",
                organisation_public_id=organisation_public_id,
                site_public_id=site_public_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    async def retrieve_limited_api_keys(
        self,
        site_public_id: str,
        *,
        organisation_public_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        `count`: the API keys, whoever owns them, limited to the site, and `owners`:
        whose they are, by name. `organisationKeys`: the organisations whose own keys
        are among them and that the caller is an Organisation Admin of, by `publicId`
        and `name`, so the dialog can link to their API Keys pages. A site that keys are
        limited to can't be deleted, so the delete dialog says so first. For the
        organisation's Organisation Admins and the site's Team Managers.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not organisation_public_id:
            raise ValueError(
                f"Expected a non-empty value for `organisation_public_id` but received {organisation_public_id!r}"
            )
        if not site_public_id:
            raise ValueError(f"Expected a non-empty value for `site_public_id` but received {site_public_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._get(
            path_template(
                "/v1/organisation/{organisation_public_id}/site/{site_public_id}/limited-api-keys",
                organisation_public_id=organisation_public_id,
                site_public_id=site_public_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class SiteResourceWithRawResponse:
    def __init__(self, site: SiteResource) -> None:
        self._site = site

        self.create = to_raw_response_wrapper(
            site.create,
        )
        self.retrieve = to_raw_response_wrapper(
            site.retrieve,
        )
        self.update = to_raw_response_wrapper(
            site.update,
        )
        self.delete = to_raw_response_wrapper(
            site.delete,
        )
        self.retrieve_limited_api_keys = to_raw_response_wrapper(
            site.retrieve_limited_api_keys,
        )


class AsyncSiteResourceWithRawResponse:
    def __init__(self, site: AsyncSiteResource) -> None:
        self._site = site

        self.create = async_to_raw_response_wrapper(
            site.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            site.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            site.update,
        )
        self.delete = async_to_raw_response_wrapper(
            site.delete,
        )
        self.retrieve_limited_api_keys = async_to_raw_response_wrapper(
            site.retrieve_limited_api_keys,
        )


class SiteResourceWithStreamingResponse:
    def __init__(self, site: SiteResource) -> None:
        self._site = site

        self.create = to_streamed_response_wrapper(
            site.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            site.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            site.update,
        )
        self.delete = to_streamed_response_wrapper(
            site.delete,
        )
        self.retrieve_limited_api_keys = to_streamed_response_wrapper(
            site.retrieve_limited_api_keys,
        )


class AsyncSiteResourceWithStreamingResponse:
    def __init__(self, site: AsyncSiteResource) -> None:
        self._site = site

        self.create = async_to_streamed_response_wrapper(
            site.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            site.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            site.update,
        )
        self.delete = async_to_streamed_response_wrapper(
            site.delete,
        )
        self.retrieve_limited_api_keys = async_to_streamed_response_wrapper(
            site.retrieve_limited_api_keys,
        )
