# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Union, Optional
from typing_extensions import TypeAlias

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["Chart", "Layout", "LayoutChartLayout"]


class LayoutChartLayout(BaseModel):
    h: int

    w: int

    x: int

    y: int


Layout: TypeAlias = Union[LayoutChartLayout, Optional[object]]


class Chart(BaseModel):
    aggregate: Optional[str] = None

    chart_type: Optional[str] = FieldInfo(alias="chartType", default=None)

    column_gantt_deadline_id: Optional[str] = FieldInfo(alias="columnGanttDeadlineId", default=None)

    column_gantt_end_date_id: Optional[str] = FieldInfo(alias="columnGanttEndDateId", default=None)

    column_gantt_start_date_id: Optional[str] = FieldInfo(alias="columnGanttStartDateId", default=None)

    column_label_id: Optional[str] = FieldInfo(alias="columnLabelId", default=None)

    column_stack_id: Optional[str] = FieldInfo(alias="columnStackId", default=None)

    column_value_ids: Optional[List[str]] = FieldInfo(alias="columnValueIds", default=None)

    layout: Optional[Layout] = None

    max_categories: Optional[int] = FieldInfo(alias="maxCategories", default=None)

    name: Optional[str] = None

    position: Optional[int] = None

    public_id: Optional[str] = FieldInfo(alias="publicId", default=None)

    show_card_label: Optional[bool] = FieldInfo(alias="showCardLabel", default=None)

    show_legend: Optional[bool] = FieldInfo(alias="showLegend", default=None)

    show_percentage: Optional[bool] = FieldInfo(alias="showPercentage", default=None)

    show_title: Optional[bool] = FieldInfo(alias="showTitle", default=None)

    show_values: Optional[bool] = FieldInfo(alias="showValues", default=None)

    sort_aggregate: Optional[str] = FieldInfo(alias="sortAggregate", default=None)
