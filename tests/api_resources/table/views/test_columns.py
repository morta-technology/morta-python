# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from morta import Morta, AsyncMorta
from tests.utils import assert_matches_type
from morta.types.table.views import (
    ColumnAddResponse,
    ColumnUpdateResponse,
    ColumnDistinctResponse,
    ColumnFormulaInfoResponse,
    ColumnValidateFormulaResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestColumns:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update(self, client: Morta) -> None:
        column = client.table.views.columns.update(
            column_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            view_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(ColumnUpdateResponse, column, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_update_with_all_params(self, client: Morta) -> None:
        column = client.table.views.columns.update(
            column_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            view_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            aggregate=0,
            alter_options={"date_conversion_format": "DD/MM/YYYY"},
            auto_fill={
                "type": "created_time",
                "allow_override": True,
                "columns": ["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
                "fill_gaps": True,
            },
            block_invalid_select_values=True,
            context={
                "process_public_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                "process_section_public_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                "project_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            },
            date_format="dateFormat",
            decimal_places=0,
            default_value="defaultValue",
            description={
                "content": {
                    "blocks": [
                        {
                            "data": {"foo": "bar"},
                            "depth": 0,
                            "entity_ranges": [
                                {
                                    "key": 0,
                                    "length": 0,
                                    "offset": 0,
                                }
                            ],
                            "inline_style_ranges": [
                                {
                                    "length": 0,
                                    "offset": 0,
                                    "style": "style",
                                }
                            ],
                            "key": "key",
                            "text": "text",
                            "type": "type",
                        }
                    ],
                    "entity_map": {"foo": "bar"},
                }
            },
            display_link=True,
            display_validation_error=True,
            export_width=0,
            formula="formula",
            formula_enabled=True,
            form_width=1,
            hard_validation=True,
            header_background_color="headerBackgroundColor",
            header_text_color="headerTextColor",
            is_indexed=True,
            is_joined=True,
            is_synced=True,
            kind="text",
            kind_options={
                "autopopulate": True,
                "expand_options_via_cell_entry": True,
                "manual_options": ["string"],
                "table_options": {
                    "column_id": "columnId",
                    "dependencies": [
                        {
                            "column_id": "columnId",
                            "column_join_id": "columnJoinId",
                        }
                    ],
                    "live_values": True,
                    "table_id": "tableId",
                    "view_id": "viewId",
                },
            },
            locked=True,
            name="name",
            public_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            required=True,
            sort_order=0,
            string_validation="stringValidation",
            thousand_separator=True,
            validation_message="validationMessage",
            validation_no_blanks=True,
            validation_no_duplicates=True,
            width=100,
        )
        assert_matches_type(ColumnUpdateResponse, column, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_update(self, client: Morta) -> None:
        response = client.table.views.columns.with_raw_response.update(
            column_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            view_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        column = response.parse()
        assert_matches_type(ColumnUpdateResponse, column, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_update(self, client: Morta) -> None:
        with client.table.views.columns.with_streaming_response.update(
            column_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            view_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            column = response.parse()
            assert_matches_type(ColumnUpdateResponse, column, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_update(self, client: Morta) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `view_id` but received ''"):
            client.table.views.columns.with_raw_response.update(
                column_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                view_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `column_id` but received ''"):
            client.table.views.columns.with_raw_response.update(
                column_id="",
                view_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_add(self, client: Morta) -> None:
        column = client.table.views.columns.add(
            view_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            required=True,
            sort_order=0,
        )
        assert_matches_type(ColumnAddResponse, column, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_add_with_all_params(self, client: Morta) -> None:
        column = client.table.views.columns.add(
            view_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            required=True,
            sort_order=0,
            aggregate=0,
            alter_options={"date_conversion_format": "DD/MM/YYYY"},
            auto_fill={
                "type": "created_time",
                "allow_override": True,
                "columns": ["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
                "fill_gaps": True,
            },
            block_invalid_select_values=True,
            context={
                "process_public_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                "process_section_public_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                "project_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            },
            date_format="dateFormat",
            decimal_places=0,
            default_value="defaultValue",
            description={
                "content": {
                    "blocks": [
                        {
                            "data": {"foo": "bar"},
                            "depth": 0,
                            "entity_ranges": [
                                {
                                    "key": 0,
                                    "length": 0,
                                    "offset": 0,
                                }
                            ],
                            "inline_style_ranges": [
                                {
                                    "length": 0,
                                    "offset": 0,
                                    "style": "style",
                                }
                            ],
                            "key": "key",
                            "text": "text",
                            "type": "type",
                        }
                    ],
                    "entity_map": {"foo": "bar"},
                }
            },
            display_link=True,
            display_validation_error=True,
            export_width=0,
            formula="formula",
            formula_enabled=True,
            form_width=1,
            hard_validation=True,
            header_background_color="headerBackgroundColor",
            header_text_color="headerTextColor",
            is_indexed=True,
            is_joined=True,
            is_synced=True,
            kind="text",
            kind_options={
                "autopopulate": True,
                "expand_options_via_cell_entry": True,
                "manual_options": ["string"],
                "table_options": {
                    "column_id": "columnId",
                    "dependencies": [
                        {
                            "column_id": "columnId",
                            "column_join_id": "columnJoinId",
                        }
                    ],
                    "live_values": True,
                    "table_id": "tableId",
                    "view_id": "viewId",
                },
            },
            locked=True,
            name="x",
            public_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            string_validation="stringValidation",
            thousand_separator=True,
            validation_message="validationMessage",
            validation_no_blanks=True,
            validation_no_duplicates=True,
            width=100,
        )
        assert_matches_type(ColumnAddResponse, column, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_add(self, client: Morta) -> None:
        response = client.table.views.columns.with_raw_response.add(
            view_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            required=True,
            sort_order=0,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        column = response.parse()
        assert_matches_type(ColumnAddResponse, column, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_add(self, client: Morta) -> None:
        with client.table.views.columns.with_streaming_response.add(
            view_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            required=True,
            sort_order=0,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            column = response.parse()
            assert_matches_type(ColumnAddResponse, column, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_add(self, client: Morta) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `view_id` but received ''"):
            client.table.views.columns.with_raw_response.add(
                view_id="",
                required=True,
                sort_order=0,
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_distinct(self, client: Morta) -> None:
        column = client.table.views.columns.distinct(
            column_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            view_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(ColumnDistinctResponse, column, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_distinct_with_all_params(self, client: Morta) -> None:
        column = client.table.views.columns.distinct(
            column_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            view_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            filter=["string"],
            group_columns=["string"],
            size=1,
        )
        assert_matches_type(ColumnDistinctResponse, column, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_distinct(self, client: Morta) -> None:
        response = client.table.views.columns.with_raw_response.distinct(
            column_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            view_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        column = response.parse()
        assert_matches_type(ColumnDistinctResponse, column, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_distinct(self, client: Morta) -> None:
        with client.table.views.columns.with_streaming_response.distinct(
            column_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            view_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            column = response.parse()
            assert_matches_type(ColumnDistinctResponse, column, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_distinct(self, client: Morta) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `view_id` but received ''"):
            client.table.views.columns.with_raw_response.distinct(
                column_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                view_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `column_id` but received ''"):
            client.table.views.columns.with_raw_response.distinct(
                column_id="",
                view_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_formula_info(self, client: Morta) -> None:
        column = client.table.views.columns.formula_info(
            column_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            view_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(ColumnFormulaInfoResponse, column, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_formula_info(self, client: Morta) -> None:
        response = client.table.views.columns.with_raw_response.formula_info(
            column_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            view_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        column = response.parse()
        assert_matches_type(ColumnFormulaInfoResponse, column, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_formula_info(self, client: Morta) -> None:
        with client.table.views.columns.with_streaming_response.formula_info(
            column_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            view_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            column = response.parse()
            assert_matches_type(ColumnFormulaInfoResponse, column, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_formula_info(self, client: Morta) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `view_id` but received ''"):
            client.table.views.columns.with_raw_response.formula_info(
                column_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                view_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `column_id` but received ''"):
            client.table.views.columns.with_raw_response.formula_info(
                column_id="",
                view_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_validate_formula(self, client: Morta) -> None:
        column = client.table.views.columns.validate_formula(
            column_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            view_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            formula="formula",
        )
        assert_matches_type(ColumnValidateFormulaResponse, column, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_validate_formula(self, client: Morta) -> None:
        response = client.table.views.columns.with_raw_response.validate_formula(
            column_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            view_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            formula="formula",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        column = response.parse()
        assert_matches_type(ColumnValidateFormulaResponse, column, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_validate_formula(self, client: Morta) -> None:
        with client.table.views.columns.with_streaming_response.validate_formula(
            column_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            view_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            formula="formula",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            column = response.parse()
            assert_matches_type(ColumnValidateFormulaResponse, column, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_path_params_validate_formula(self, client: Morta) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `view_id` but received ''"):
            client.table.views.columns.with_raw_response.validate_formula(
                column_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                view_id="",
                formula="formula",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `column_id` but received ''"):
            client.table.views.columns.with_raw_response.validate_formula(
                column_id="",
                view_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                formula="formula",
            )


class TestAsyncColumns:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update(self, async_client: AsyncMorta) -> None:
        column = await async_client.table.views.columns.update(
            column_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            view_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(ColumnUpdateResponse, column, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncMorta) -> None:
        column = await async_client.table.views.columns.update(
            column_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            view_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            aggregate=0,
            alter_options={"date_conversion_format": "DD/MM/YYYY"},
            auto_fill={
                "type": "created_time",
                "allow_override": True,
                "columns": ["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
                "fill_gaps": True,
            },
            block_invalid_select_values=True,
            context={
                "process_public_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                "process_section_public_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                "project_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            },
            date_format="dateFormat",
            decimal_places=0,
            default_value="defaultValue",
            description={
                "content": {
                    "blocks": [
                        {
                            "data": {"foo": "bar"},
                            "depth": 0,
                            "entity_ranges": [
                                {
                                    "key": 0,
                                    "length": 0,
                                    "offset": 0,
                                }
                            ],
                            "inline_style_ranges": [
                                {
                                    "length": 0,
                                    "offset": 0,
                                    "style": "style",
                                }
                            ],
                            "key": "key",
                            "text": "text",
                            "type": "type",
                        }
                    ],
                    "entity_map": {"foo": "bar"},
                }
            },
            display_link=True,
            display_validation_error=True,
            export_width=0,
            formula="formula",
            formula_enabled=True,
            form_width=1,
            hard_validation=True,
            header_background_color="headerBackgroundColor",
            header_text_color="headerTextColor",
            is_indexed=True,
            is_joined=True,
            is_synced=True,
            kind="text",
            kind_options={
                "autopopulate": True,
                "expand_options_via_cell_entry": True,
                "manual_options": ["string"],
                "table_options": {
                    "column_id": "columnId",
                    "dependencies": [
                        {
                            "column_id": "columnId",
                            "column_join_id": "columnJoinId",
                        }
                    ],
                    "live_values": True,
                    "table_id": "tableId",
                    "view_id": "viewId",
                },
            },
            locked=True,
            name="name",
            public_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            required=True,
            sort_order=0,
            string_validation="stringValidation",
            thousand_separator=True,
            validation_message="validationMessage",
            validation_no_blanks=True,
            validation_no_duplicates=True,
            width=100,
        )
        assert_matches_type(ColumnUpdateResponse, column, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_update(self, async_client: AsyncMorta) -> None:
        response = await async_client.table.views.columns.with_raw_response.update(
            column_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            view_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        column = await response.parse()
        assert_matches_type(ColumnUpdateResponse, column, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncMorta) -> None:
        async with async_client.table.views.columns.with_streaming_response.update(
            column_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            view_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            column = await response.parse()
            assert_matches_type(ColumnUpdateResponse, column, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_update(self, async_client: AsyncMorta) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `view_id` but received ''"):
            await async_client.table.views.columns.with_raw_response.update(
                column_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                view_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `column_id` but received ''"):
            await async_client.table.views.columns.with_raw_response.update(
                column_id="",
                view_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_add(self, async_client: AsyncMorta) -> None:
        column = await async_client.table.views.columns.add(
            view_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            required=True,
            sort_order=0,
        )
        assert_matches_type(ColumnAddResponse, column, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_add_with_all_params(self, async_client: AsyncMorta) -> None:
        column = await async_client.table.views.columns.add(
            view_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            required=True,
            sort_order=0,
            aggregate=0,
            alter_options={"date_conversion_format": "DD/MM/YYYY"},
            auto_fill={
                "type": "created_time",
                "allow_override": True,
                "columns": ["182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e"],
                "fill_gaps": True,
            },
            block_invalid_select_values=True,
            context={
                "process_public_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                "process_section_public_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                "project_id": "182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            },
            date_format="dateFormat",
            decimal_places=0,
            default_value="defaultValue",
            description={
                "content": {
                    "blocks": [
                        {
                            "data": {"foo": "bar"},
                            "depth": 0,
                            "entity_ranges": [
                                {
                                    "key": 0,
                                    "length": 0,
                                    "offset": 0,
                                }
                            ],
                            "inline_style_ranges": [
                                {
                                    "length": 0,
                                    "offset": 0,
                                    "style": "style",
                                }
                            ],
                            "key": "key",
                            "text": "text",
                            "type": "type",
                        }
                    ],
                    "entity_map": {"foo": "bar"},
                }
            },
            display_link=True,
            display_validation_error=True,
            export_width=0,
            formula="formula",
            formula_enabled=True,
            form_width=1,
            hard_validation=True,
            header_background_color="headerBackgroundColor",
            header_text_color="headerTextColor",
            is_indexed=True,
            is_joined=True,
            is_synced=True,
            kind="text",
            kind_options={
                "autopopulate": True,
                "expand_options_via_cell_entry": True,
                "manual_options": ["string"],
                "table_options": {
                    "column_id": "columnId",
                    "dependencies": [
                        {
                            "column_id": "columnId",
                            "column_join_id": "columnJoinId",
                        }
                    ],
                    "live_values": True,
                    "table_id": "tableId",
                    "view_id": "viewId",
                },
            },
            locked=True,
            name="x",
            public_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            string_validation="stringValidation",
            thousand_separator=True,
            validation_message="validationMessage",
            validation_no_blanks=True,
            validation_no_duplicates=True,
            width=100,
        )
        assert_matches_type(ColumnAddResponse, column, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_add(self, async_client: AsyncMorta) -> None:
        response = await async_client.table.views.columns.with_raw_response.add(
            view_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            required=True,
            sort_order=0,
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        column = await response.parse()
        assert_matches_type(ColumnAddResponse, column, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_add(self, async_client: AsyncMorta) -> None:
        async with async_client.table.views.columns.with_streaming_response.add(
            view_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            required=True,
            sort_order=0,
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            column = await response.parse()
            assert_matches_type(ColumnAddResponse, column, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_add(self, async_client: AsyncMorta) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `view_id` but received ''"):
            await async_client.table.views.columns.with_raw_response.add(
                view_id="",
                required=True,
                sort_order=0,
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_distinct(self, async_client: AsyncMorta) -> None:
        column = await async_client.table.views.columns.distinct(
            column_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            view_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(ColumnDistinctResponse, column, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_distinct_with_all_params(self, async_client: AsyncMorta) -> None:
        column = await async_client.table.views.columns.distinct(
            column_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            view_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            filter=["string"],
            group_columns=["string"],
            size=1,
        )
        assert_matches_type(ColumnDistinctResponse, column, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_distinct(self, async_client: AsyncMorta) -> None:
        response = await async_client.table.views.columns.with_raw_response.distinct(
            column_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            view_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        column = await response.parse()
        assert_matches_type(ColumnDistinctResponse, column, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_distinct(self, async_client: AsyncMorta) -> None:
        async with async_client.table.views.columns.with_streaming_response.distinct(
            column_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            view_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            column = await response.parse()
            assert_matches_type(ColumnDistinctResponse, column, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_distinct(self, async_client: AsyncMorta) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `view_id` but received ''"):
            await async_client.table.views.columns.with_raw_response.distinct(
                column_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                view_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `column_id` but received ''"):
            await async_client.table.views.columns.with_raw_response.distinct(
                column_id="",
                view_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_formula_info(self, async_client: AsyncMorta) -> None:
        column = await async_client.table.views.columns.formula_info(
            column_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            view_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )
        assert_matches_type(ColumnFormulaInfoResponse, column, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_formula_info(self, async_client: AsyncMorta) -> None:
        response = await async_client.table.views.columns.with_raw_response.formula_info(
            column_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            view_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        column = await response.parse()
        assert_matches_type(ColumnFormulaInfoResponse, column, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_formula_info(self, async_client: AsyncMorta) -> None:
        async with async_client.table.views.columns.with_streaming_response.formula_info(
            column_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            view_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            column = await response.parse()
            assert_matches_type(ColumnFormulaInfoResponse, column, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_formula_info(self, async_client: AsyncMorta) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `view_id` but received ''"):
            await async_client.table.views.columns.with_raw_response.formula_info(
                column_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                view_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `column_id` but received ''"):
            await async_client.table.views.columns.with_raw_response.formula_info(
                column_id="",
                view_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_validate_formula(self, async_client: AsyncMorta) -> None:
        column = await async_client.table.views.columns.validate_formula(
            column_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            view_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            formula="formula",
        )
        assert_matches_type(ColumnValidateFormulaResponse, column, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_validate_formula(self, async_client: AsyncMorta) -> None:
        response = await async_client.table.views.columns.with_raw_response.validate_formula(
            column_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            view_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            formula="formula",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        column = await response.parse()
        assert_matches_type(ColumnValidateFormulaResponse, column, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_validate_formula(self, async_client: AsyncMorta) -> None:
        async with async_client.table.views.columns.with_streaming_response.validate_formula(
            column_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            view_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
            formula="formula",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            column = await response.parse()
            assert_matches_type(ColumnValidateFormulaResponse, column, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_path_params_validate_formula(self, async_client: AsyncMorta) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `view_id` but received ''"):
            await async_client.table.views.columns.with_raw_response.validate_formula(
                column_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                view_id="",
                formula="formula",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `column_id` but received ''"):
            await async_client.table.views.columns.with_raw_response.validate_formula(
                column_id="",
                view_id="182bd5e5-6e1a-4fe4-a799-aa6d9a6ab26e",
                formula="formula",
            )
