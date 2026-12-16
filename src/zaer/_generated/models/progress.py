from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.event import Event
  from ..models.quick_check import QuickCheck
  from ..models.visitor_progress import VisitorProgress





T = TypeVar("T", bound="Progress")



@_attrs_define
class Progress:
    """ 
        Attributes:
            done (int):
            time_left_s (float | None):
            elapsed_s (float | None):
            quick_check (QuickCheck):
            visitors (list[VisitorProgress]):
            timeline (list[Event]): The latest 20.
     """

    done: int
    time_left_s: float | None
    elapsed_s: float | None
    quick_check: QuickCheck
    visitors: list[VisitorProgress]
    timeline: list[Event]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.event import Event # noqa: PLC0415
        from ..models.quick_check import QuickCheck # noqa: PLC0415
        from ..models.visitor_progress import VisitorProgress # noqa: PLC0415
        done = self.done

        time_left_s: float | None
        time_left_s = self.time_left_s

        elapsed_s: float | None
        elapsed_s = self.elapsed_s

        quick_check = self.quick_check.to_dict()

        visitors = []
        for visitors_item_data in self.visitors:
            visitors_item = visitors_item_data.to_dict()
            visitors.append(visitors_item)



        timeline = []
        for timeline_item_data in self.timeline:
            timeline_item = timeline_item_data.to_dict()
            timeline.append(timeline_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "done": done,
            "time_left_s": time_left_s,
            "elapsed_s": elapsed_s,
            "quick_check": quick_check,
            "visitors": visitors,
            "timeline": timeline,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.event import Event # noqa: PLC0415
        from ..models.quick_check import QuickCheck # noqa: PLC0415
        from ..models.visitor_progress import VisitorProgress # noqa: PLC0415
        d = dict(src_dict)
        done = d.pop("done")

        def _parse_time_left_s(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        time_left_s = _parse_time_left_s(d.pop("time_left_s"))


        def _parse_elapsed_s(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        elapsed_s = _parse_elapsed_s(d.pop("elapsed_s"))


        quick_check = QuickCheck.from_dict(d.pop("quick_check"))




        visitors = []
        _visitors = d.pop("visitors")
        for visitors_item_data in (_visitors):
            visitors_item = VisitorProgress.from_dict(visitors_item_data)



            visitors.append(visitors_item)


        timeline = []
        _timeline = d.pop("timeline")
        for timeline_item_data in (_timeline):
            timeline_item = Event.from_dict(timeline_item_data)



            timeline.append(timeline_item)


        progress = cls(
            done=done,
            time_left_s=time_left_s,
            elapsed_s=elapsed_s,
            quick_check=quick_check,
            visitors=visitors,
            timeline=timeline,
        )


        progress.additional_properties = d
        return progress

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
