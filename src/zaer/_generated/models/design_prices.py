from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="DesignPrices")



@_attrs_define
class DesignPrices:
    """ 
        Attributes:
            run_cents (int):
            screen_cents (int):
            visitor_cents (int):
     """

    run_cents: int
    screen_cents: int
    visitor_cents: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        run_cents = self.run_cents

        screen_cents = self.screen_cents

        visitor_cents = self.visitor_cents


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "run_cents": run_cents,
            "screen_cents": screen_cents,
            "visitor_cents": visitor_cents,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        run_cents = d.pop("run_cents")

        screen_cents = d.pop("screen_cents")

        visitor_cents = d.pop("visitor_cents")

        design_prices = cls(
            run_cents=run_cents,
            screen_cents=screen_cents,
            visitor_cents=visitor_cents,
        )


        design_prices.additional_properties = d
        return design_prices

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
