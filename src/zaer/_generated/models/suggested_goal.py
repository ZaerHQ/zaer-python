from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.goal_need import GoalNeed
from typing import cast






T = TypeVar("T", bound="SuggestedGoal")



@_attrs_define
class SuggestedGoal:
    """ 
        Attributes:
            text (str): (site)
            needs (list[GoalNeed]):
     """

    text: str
    needs: list[GoalNeed]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        text = self.text

        needs = []
        for needs_item_data in self.needs:
            needs_item = needs_item_data.value
            needs.append(needs_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "text": text,
            "needs": needs,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        text = d.pop("text")

        needs = []
        _needs = d.pop("needs")
        for needs_item_data in (_needs):
            needs_item = GoalNeed(needs_item_data)



            needs.append(needs_item)


        suggested_goal = cls(
            text=text,
            needs=needs,
        )


        suggested_goal.additional_properties = d
        return suggested_goal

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
