from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="StartBody")



@_attrs_define
class StartBody:
    """ 
        Attributes:
            max_price_cents (int): The most you agree to pay. Under the real price: 409, nothing spent.
            person_pressed (bool | Unset): Ignored unless the call comes through Zaer's MCP. Default: False.
     """

    max_price_cents: int
    person_pressed: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        max_price_cents = self.max_price_cents

        person_pressed = self.person_pressed


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "max_price_cents": max_price_cents,
        })
        if person_pressed is not UNSET:
            field_dict["person_pressed"] = person_pressed

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        max_price_cents = d.pop("max_price_cents")

        person_pressed = d.pop("person_pressed", UNSET)

        start_body = cls(
            max_price_cents=max_price_cents,
            person_pressed=person_pressed,
        )


        start_body.additional_properties = d
        return start_body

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
