from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime






T = TypeVar("T", bound="CallerCap")



@_attrs_define
class CallerCap:
    """ The key's or connection's monthly cap: what its runs and checks were charged this UTC month, less returns.

        Attributes:
            cap_cents (int):
            spent_cents (int):
            left_cents (int):
            currency (str):
            resets_at (datetime.datetime):
     """

    cap_cents: int
    spent_cents: int
    left_cents: int
    currency: str
    resets_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        cap_cents = self.cap_cents

        spent_cents = self.spent_cents

        left_cents = self.left_cents

        currency = self.currency

        resets_at = self.resets_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "cap_cents": cap_cents,
            "spent_cents": spent_cents,
            "left_cents": left_cents,
            "currency": currency,
            "resets_at": resets_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cap_cents = d.pop("cap_cents")

        spent_cents = d.pop("spent_cents")

        left_cents = d.pop("left_cents")

        currency = d.pop("currency")

        resets_at = datetime.datetime.fromisoformat(d.pop("resets_at"))




        caller_cap = cls(
            cap_cents=cap_cents,
            spent_cents=spent_cents,
            left_cents=left_cents,
            currency=currency,
            resets_at=resets_at,
        )


        caller_cap.additional_properties = d
        return caller_cap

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
