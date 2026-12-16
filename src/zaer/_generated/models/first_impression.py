from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="FirstImpression")



@_attrs_define
class FirstImpression:
    """ 
        Attributes:
            aesthetic (float):
            colorfulness (float):
            clutter (float):
            trust (float):
     """

    aesthetic: float
    colorfulness: float
    clutter: float
    trust: float
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        aesthetic = self.aesthetic

        colorfulness = self.colorfulness

        clutter = self.clutter

        trust = self.trust


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "aesthetic": aesthetic,
            "colorfulness": colorfulness,
            "clutter": clutter,
            "trust": trust,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        aesthetic = d.pop("aesthetic")

        colorfulness = d.pop("colorfulness")

        clutter = d.pop("clutter")

        trust = d.pop("trust")

        first_impression = cls(
            aesthetic=aesthetic,
            colorfulness=colorfulness,
            clutter=clutter,
            trust=trust,
        )


        first_impression.additional_properties = d
        return first_impression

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
