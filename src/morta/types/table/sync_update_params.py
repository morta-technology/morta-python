# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict
from typing_extensions import Literal, Required, Annotated, TypedDict

from ..._utils import PropertyInfo
from ..base_request_context_param import BaseRequestContextParam

__all__ = ["SyncUpdateParams"]


class SyncUpdateParams(TypedDict, total=False):
    table_id: Required[str]

    type: Required[
        Literal[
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
    ]

    context: BaseRequestContextParam

    sync_all_hubs: Annotated[bool, PropertyInfo(alias="syncAllHubs")]

    sync_fields: Annotated[Dict[str, object], PropertyInfo(alias="syncFields")]
