from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="Struggled")



@_attrs_define
class Struggled:
    """ 
        Attributes:
            hit (int):
            reached (int | None):
            text (str):
     """

    hit: int
    reached: int | None
    text: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        hit = self.hit

        reached: int | None
        reached = self.reached

        text = self.text


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "hit": hit,
            "reached": reached,
            "text": text,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        hit = d.pop("hit")

        def _parse_reached(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        reached = _parse_reached(d.pop("reached"))


        text = d.pop("text")

        struggled = cls(
            hit=hit,
            reached=reached,
            text=text,
        )


        struggled.additional_properties = d
        return struggled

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
