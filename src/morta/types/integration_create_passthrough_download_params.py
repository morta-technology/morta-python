# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Optional
from typing_extensions import Literal, Required, Annotated, TypedDict

from .._utils import PropertyInfo
from .base_request_context_param import BaseRequestContextParam

__all__ = ["IntegrationCreatePassthroughDownloadParams"]


class IntegrationCreatePassthroughDownloadParams(TypedDict, total=False):
    method: Required[Literal["GET", "PUT", "POST", "DELETE", "PATCH"]]

    path: Required[str]

    source_system: Required[
        Annotated[
            Literal[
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
            PropertyInfo(alias="sourceSystem"),
        ]
    ]

    context: BaseRequestContextParam

    data: object

    data_encoding: Annotated[Optional[Literal["base64"]], PropertyInfo(alias="dataEncoding")]

    headers: Optional[Dict[str, object]]

    on_behalf_user_id: Annotated[Optional[str], PropertyInfo(alias="onBehalfUserId")]
