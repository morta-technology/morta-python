# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import httpx
import pytest
from respx import MockRouter

from morta import Morta, AsyncMorta
from tests.utils import assert_matches_type
from morta._response import (
    BinaryAPIResponse,
    AsyncBinaryAPIResponse,
    StreamedBinaryAPIResponse,
    AsyncStreamedBinaryAPIResponse,
)
from morta.types.integrations import (
    FileListResponse,
    FileRetrieveResponse,
    FileRetrieveSearchResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestFiles:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: Morta) -> None:
        file = client.integrations.files.retrieve(
            "ref",
        )
        assert_matches_type(FileRetrieveResponse, file, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: Morta) -> None:
        response = client.integrations.files.with_raw_response.retrieve(
            "ref",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        file = response.parse()
        assert_matches_type(FileRetrieveResponse, file, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: Morta) -> None:
        with client.integrations.files.with_streaming_response.retrieve(
            "ref",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            file = response.parse()
            assert_matches_type(FileRetrieveResponse, file, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_retrieve(self, client: Morta) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `ref` but received ''"):
            client.integrations.files.with_raw_response.retrieve(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Morta) -> None:
        file = client.integrations.files.list()
        assert_matches_type(FileListResponse, file, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Morta) -> None:
        file = client.integrations.files.list(
            extensions="extensions",
            parent="parent",
            provider="provider",
        )
        assert_matches_type(FileListResponse, file, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Morta) -> None:
        response = client.integrations.files.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        file = response.parse()
        assert_matches_type(FileListResponse, file, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Morta) -> None:
        with client.integrations.files.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            file = response.parse()
            assert_matches_type(FileListResponse, file, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_method_retrieve_download(self, client: Morta, respx_mock: MockRouter) -> None:
        respx_mock.get("/v1/integrations/files/ref/download").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )
        file = client.integrations.files.retrieve_download(
            ref="ref",
        )
        assert file.is_closed
        assert file.json() == {"foo": "bar"}
        assert cast(Any, file.is_closed) is True
        assert isinstance(file, BinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_method_retrieve_download_with_all_params(self, client: Morta, respx_mock: MockRouter) -> None:
        respx_mock.get("/v1/integrations/files/ref/download").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )
        file = client.integrations.files.retrieve_download(
            ref="ref",
            inline=True,
        )
        assert file.is_closed
        assert file.json() == {"foo": "bar"}
        assert cast(Any, file.is_closed) is True
        assert isinstance(file, BinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_raw_response_retrieve_download(self, client: Morta, respx_mock: MockRouter) -> None:
        respx_mock.get("/v1/integrations/files/ref/download").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )

        file = client.integrations.files.with_raw_response.retrieve_download(
            ref="ref",
        )

        assert file.is_closed is True
        assert file.http_request.headers.get("X-Stainless-Lang") == "python"
        assert file.json() == {"foo": "bar"}
        assert isinstance(file, BinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_streaming_response_retrieve_download(self, client: Morta, respx_mock: MockRouter) -> None:
        respx_mock.get("/v1/integrations/files/ref/download").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )
        with client.integrations.files.with_streaming_response.retrieve_download(
            ref="ref",
        ) as file:
            assert not file.is_closed
            assert file.http_request.headers.get("X-Stainless-Lang") == "python"

            assert file.json() == {"foo": "bar"}
            assert cast(Any, file.is_closed) is True
            assert isinstance(file, StreamedBinaryAPIResponse)

        assert cast(Any, file.is_closed) is True

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    def test_path_params_retrieve_download(self, client: Morta) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `ref` but received ''"):
            client.integrations.files.with_raw_response.retrieve_download(
                ref="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_search(self, client: Morta) -> None:
        file = client.integrations.files.retrieve_search(
            query="query",
            within="within",
        )
        assert_matches_type(FileRetrieveSearchResponse, file, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_search_with_all_params(self, client: Morta) -> None:
        file = client.integrations.files.retrieve_search(
            query="query",
            within="within",
            extensions="extensions",
        )
        assert_matches_type(FileRetrieveSearchResponse, file, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve_search(self, client: Morta) -> None:
        response = client.integrations.files.with_raw_response.retrieve_search(
            query="query",
            within="within",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        file = response.parse()
        assert_matches_type(FileRetrieveSearchResponse, file, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve_search(self, client: Morta) -> None:
        with client.integrations.files.with_streaming_response.retrieve_search(
            query="query",
            within="within",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            file = response.parse()
            assert_matches_type(FileRetrieveSearchResponse, file, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_spreadsheet_preview(self, client: Morta) -> None:
        file = client.integrations.files.spreadsheet_preview(
            ref="ref",
        )
        assert file is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_spreadsheet_preview_with_all_params(self, client: Morta) -> None:
        file = client.integrations.files.spreadsheet_preview(
            ref="ref",
            header_row=0,
            key_columns=["string"],
            sheet_name="sheetName",
        )
        assert file is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_spreadsheet_preview(self, client: Morta) -> None:
        response = client.integrations.files.with_raw_response.spreadsheet_preview(
            ref="ref",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        file = response.parse()
        assert file is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_spreadsheet_preview(self, client: Morta) -> None:
        with client.integrations.files.with_streaming_response.spreadsheet_preview(
            ref="ref",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            file = response.parse()
            assert file is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_spreadsheet_preview(self, client: Morta) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `ref` but received ''"):
            client.integrations.files.with_raw_response.spreadsheet_preview(
                ref="",
            )


class TestAsyncFiles:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncMorta) -> None:
        file = await async_client.integrations.files.retrieve(
            "ref",
        )
        assert_matches_type(FileRetrieveResponse, file, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncMorta) -> None:
        response = await async_client.integrations.files.with_raw_response.retrieve(
            "ref",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        file = await response.parse()
        assert_matches_type(FileRetrieveResponse, file, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncMorta) -> None:
        async with async_client.integrations.files.with_streaming_response.retrieve(
            "ref",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            file = await response.parse()
            assert_matches_type(FileRetrieveResponse, file, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncMorta) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `ref` but received ''"):
            await async_client.integrations.files.with_raw_response.retrieve(
                "",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncMorta) -> None:
        file = await async_client.integrations.files.list()
        assert_matches_type(FileListResponse, file, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncMorta) -> None:
        file = await async_client.integrations.files.list(
            extensions="extensions",
            parent="parent",
            provider="provider",
        )
        assert_matches_type(FileListResponse, file, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncMorta) -> None:
        response = await async_client.integrations.files.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        file = await response.parse()
        assert_matches_type(FileListResponse, file, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncMorta) -> None:
        async with async_client.integrations.files.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            file = await response.parse()
            assert_matches_type(FileListResponse, file, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_method_retrieve_download(self, async_client: AsyncMorta, respx_mock: MockRouter) -> None:
        respx_mock.get("/v1/integrations/files/ref/download").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )
        file = await async_client.integrations.files.retrieve_download(
            ref="ref",
        )
        assert file.is_closed
        assert await file.json() == {"foo": "bar"}
        assert cast(Any, file.is_closed) is True
        assert isinstance(file, AsyncBinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_method_retrieve_download_with_all_params(
        self, async_client: AsyncMorta, respx_mock: MockRouter
    ) -> None:
        respx_mock.get("/v1/integrations/files/ref/download").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )
        file = await async_client.integrations.files.retrieve_download(
            ref="ref",
            inline=True,
        )
        assert file.is_closed
        assert await file.json() == {"foo": "bar"}
        assert cast(Any, file.is_closed) is True
        assert isinstance(file, AsyncBinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_raw_response_retrieve_download(self, async_client: AsyncMorta, respx_mock: MockRouter) -> None:
        respx_mock.get("/v1/integrations/files/ref/download").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )

        file = await async_client.integrations.files.with_raw_response.retrieve_download(
            ref="ref",
        )

        assert file.is_closed is True
        assert file.http_request.headers.get("X-Stainless-Lang") == "python"
        assert await file.json() == {"foo": "bar"}
        assert isinstance(file, AsyncBinaryAPIResponse)

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_streaming_response_retrieve_download(self, async_client: AsyncMorta, respx_mock: MockRouter) -> None:
        respx_mock.get("/v1/integrations/files/ref/download").mock(
            return_value=httpx.Response(200, json={"foo": "bar"})
        )
        async with async_client.integrations.files.with_streaming_response.retrieve_download(
            ref="ref",
        ) as file:
            assert not file.is_closed
            assert file.http_request.headers.get("X-Stainless-Lang") == "python"

            assert await file.json() == {"foo": "bar"}
            assert cast(Any, file.is_closed) is True
            assert isinstance(file, AsyncStreamedBinaryAPIResponse)

        assert cast(Any, file.is_closed) is True

    @parametrize
    @pytest.mark.respx(base_url=base_url)
    async def test_path_params_retrieve_download(self, async_client: AsyncMorta) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `ref` but received ''"):
            await async_client.integrations.files.with_raw_response.retrieve_download(
                ref="",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_search(self, async_client: AsyncMorta) -> None:
        file = await async_client.integrations.files.retrieve_search(
            query="query",
            within="within",
        )
        assert_matches_type(FileRetrieveSearchResponse, file, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_search_with_all_params(self, async_client: AsyncMorta) -> None:
        file = await async_client.integrations.files.retrieve_search(
            query="query",
            within="within",
            extensions="extensions",
        )
        assert_matches_type(FileRetrieveSearchResponse, file, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve_search(self, async_client: AsyncMorta) -> None:
        response = await async_client.integrations.files.with_raw_response.retrieve_search(
            query="query",
            within="within",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        file = await response.parse()
        assert_matches_type(FileRetrieveSearchResponse, file, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve_search(self, async_client: AsyncMorta) -> None:
        async with async_client.integrations.files.with_streaming_response.retrieve_search(
            query="query",
            within="within",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            file = await response.parse()
            assert_matches_type(FileRetrieveSearchResponse, file, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_spreadsheet_preview(self, async_client: AsyncMorta) -> None:
        file = await async_client.integrations.files.spreadsheet_preview(
            ref="ref",
        )
        assert file is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_spreadsheet_preview_with_all_params(self, async_client: AsyncMorta) -> None:
        file = await async_client.integrations.files.spreadsheet_preview(
            ref="ref",
            header_row=0,
            key_columns=["string"],
            sheet_name="sheetName",
        )
        assert file is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_spreadsheet_preview(self, async_client: AsyncMorta) -> None:
        response = await async_client.integrations.files.with_raw_response.spreadsheet_preview(
            ref="ref",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        file = await response.parse()
        assert file is None

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_spreadsheet_preview(self, async_client: AsyncMorta) -> None:
        async with async_client.integrations.files.with_streaming_response.spreadsheet_preview(
            ref="ref",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            file = await response.parse()
            assert file is None

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_spreadsheet_preview(self, async_client: AsyncMorta) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `ref` but received ''"):
            await async_client.integrations.files.with_raw_response.spreadsheet_preview(
                ref="",
            )
