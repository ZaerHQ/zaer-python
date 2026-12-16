from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="WhatHappened")



@_attrs_define
class WhatHappened:
    """ 
        Attributes:
            kind (str):
            element (None | str): (site)
            visitors (int):
            of (int):
            text (str):
     """

    kind: str
    element: None | str
    visitors: int
    of: int
    text: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        element: None | str
        element = self.element

        visitors = self.visitors

        of = self.of

        text = self.text


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "kind": kind,
            "element": element,
            "visitors": visitors,
            "of": of,
            "text": text,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = d.pop("kind")

        def _parse_element(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        element = _parse_element(d.pop("element"))


        visitors = d.pop("visitors")

        of = d.pop("of")

        text = d.pop("text")

        what_happened = cls(
            kind=kind,
            element=element,
            visitors=visitors,
            of=of,
            text=text,
        )


        what_happened.additional_properties = d
        return what_happened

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
