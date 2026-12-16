from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="LiveSpeed")



@_attrs_define
class LiveSpeed:
    """ 
        Attributes:
            load (Any):
            errors (list[Any]):
            failed_calls (list[Any]):
            slow_elements (list[Any]):
     """

    load: Any
    errors: list[Any]
    failed_calls: list[Any]
    slow_elements: list[Any]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        load = self.load

        errors = self.errors



        failed_calls = self.failed_calls



        slow_elements = self.slow_elements




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "load": load,
            "errors": errors,
            "failed_calls": failed_calls,
            "slow_elements": slow_elements,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        load = d.pop("load")

        errors = cast(list[Any], d.pop("errors"))


        failed_calls = cast(list[Any], d.pop("failed_calls"))


        slow_elements = cast(list[Any], d.pop("slow_elements"))


        live_speed = cls(
            load=load,
            errors=errors,
            failed_calls=failed_calls,
            slow_elements=slow_elements,
        )


        live_speed.additional_properties = d
        return live_speed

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
