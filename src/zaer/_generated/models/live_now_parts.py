from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="LiveNowParts")



@_attrs_define
class LiveNowParts:
    """ 
        Attributes:
            visitors (int):
            by_page (list[Any]):
            by_device (list[Any]):
            by_country (list[Any]):
            stalled_journeys (int):
            error_spike (bool):
     """

    visitors: int
    by_page: list[Any]
    by_device: list[Any]
    by_country: list[Any]
    stalled_journeys: int
    error_spike: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        visitors = self.visitors

        by_page = self.by_page



        by_device = self.by_device



        by_country = self.by_country



        stalled_journeys = self.stalled_journeys

        error_spike = self.error_spike


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "visitors": visitors,
            "by_page": by_page,
            "by_device": by_device,
            "by_country": by_country,
            "stalled_journeys": stalled_journeys,
            "error_spike": error_spike,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        visitors = d.pop("visitors")

        by_page = cast(list[Any], d.pop("by_page"))


        by_device = cast(list[Any], d.pop("by_device"))


        by_country = cast(list[Any], d.pop("by_country"))


        stalled_journeys = d.pop("stalled_journeys")

        error_spike = d.pop("error_spike")

        live_now_parts = cls(
            visitors=visitors,
            by_page=by_page,
            by_device=by_device,
            by_country=by_country,
            stalled_journeys=stalled_journeys,
            error_spike=error_spike,
        )


        live_now_parts.additional_properties = d
        return live_now_parts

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
