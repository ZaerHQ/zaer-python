from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="MoneyReturnedData")



@_attrs_define
class MoneyReturnedData:
    """ 
        Attributes:
            run_id (str):
            returned_cents (int):
            returned_visitors (int):
            currency (str):
            reason (str):
     """

    run_id: str
    returned_cents: int
    returned_visitors: int
    currency: str
    reason: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        run_id = self.run_id

        returned_cents = self.returned_cents

        returned_visitors = self.returned_visitors

        currency = self.currency

        reason = self.reason


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "run_id": run_id,
            "returned_cents": returned_cents,
            "returned_visitors": returned_visitors,
            "currency": currency,
            "reason": reason,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        run_id = d.pop("run_id")

        returned_cents = d.pop("returned_cents")

        returned_visitors = d.pop("returned_visitors")

        currency = d.pop("currency")

        reason = d.pop("reason")

        money_returned_data = cls(
            run_id=run_id,
            returned_cents=returned_cents,
            returned_visitors=returned_visitors,
            currency=currency,
            reason=reason,
        )


        money_returned_data.additional_properties = d
        return money_returned_data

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
