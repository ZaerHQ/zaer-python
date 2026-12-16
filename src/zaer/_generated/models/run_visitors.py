from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.visitor_setup import VisitorSetup





T = TypeVar("T", bound="RunVisitors")



@_attrs_define
class RunVisitors:
    """ 
        Attributes:
            asked (int):
            reached_goal (int | None):
            gave_up (int | None):
            stopped (int | None):
            setup (VisitorSetup):
     """

    asked: int
    reached_goal: int | None
    gave_up: int | None
    stopped: int | None
    setup: VisitorSetup
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.visitor_setup import VisitorSetup # noqa: PLC0415
        asked = self.asked

        reached_goal: int | None
        reached_goal = self.reached_goal

        gave_up: int | None
        gave_up = self.gave_up

        stopped: int | None
        stopped = self.stopped

        setup = self.setup.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "asked": asked,
            "reached_goal": reached_goal,
            "gave_up": gave_up,
            "stopped": stopped,
            "setup": setup,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.visitor_setup import VisitorSetup # noqa: PLC0415
        d = dict(src_dict)
        asked = d.pop("asked")

        def _parse_reached_goal(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        reached_goal = _parse_reached_goal(d.pop("reached_goal"))


        def _parse_gave_up(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        gave_up = _parse_gave_up(d.pop("gave_up"))


        def _parse_stopped(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        stopped = _parse_stopped(d.pop("stopped"))


        setup = VisitorSetup.from_dict(d.pop("setup"))




        run_visitors = cls(
            asked=asked,
            reached_goal=reached_goal,
            gave_up=gave_up,
            stopped=stopped,
            setup=setup,
        )


        run_visitors.additional_properties = d
        return run_visitors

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
