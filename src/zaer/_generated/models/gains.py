from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.gain import Gain





T = TypeVar("T", bound="Gains")



@_attrs_define
class Gains:
    """ 
        Attributes:
            readability (Gain):
            stands_out (Gain):
            tap_target (Gain):
            leads_to_goal (Gain):
            hard_to_find (Gain):
     """

    readability: Gain
    stands_out: Gain
    tap_target: Gain
    leads_to_goal: Gain
    hard_to_find: Gain
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.gain import Gain # noqa: PLC0415
        readability = self.readability.to_dict()

        stands_out = self.stands_out.to_dict()

        tap_target = self.tap_target.to_dict()

        leads_to_goal = self.leads_to_goal.to_dict()

        hard_to_find = self.hard_to_find.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "readability": readability,
            "stands_out": stands_out,
            "tap_target": tap_target,
            "leads_to_goal": leads_to_goal,
            "hard_to_find": hard_to_find,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.gain import Gain # noqa: PLC0415
        d = dict(src_dict)
        readability = Gain.from_dict(d.pop("readability"))




        stands_out = Gain.from_dict(d.pop("stands_out"))




        tap_target = Gain.from_dict(d.pop("tap_target"))




        leads_to_goal = Gain.from_dict(d.pop("leads_to_goal"))




        hard_to_find = Gain.from_dict(d.pop("hard_to_find"))




        gains = cls(
            readability=readability,
            stands_out=stands_out,
            tap_target=tap_target,
            leads_to_goal=leads_to_goal,
            hard_to_find=hard_to_find,
        )


        gains.additional_properties = d
        return gains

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
