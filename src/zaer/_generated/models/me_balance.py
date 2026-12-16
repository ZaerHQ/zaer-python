from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="MeBalance")



@_attrs_define
class MeBalance:
    """ 
        Attributes:
            team_cents (int):
            promo_cents (int):
            own_cents (int):
            usable_cents (int): What a start may use: the team's money only when its owner allows it.
            currency (str):
     """

    team_cents: int
    promo_cents: int
    own_cents: int
    usable_cents: int
    currency: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        team_cents = self.team_cents

        promo_cents = self.promo_cents

        own_cents = self.own_cents

        usable_cents = self.usable_cents

        currency = self.currency


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "team_cents": team_cents,
            "promo_cents": promo_cents,
            "own_cents": own_cents,
            "usable_cents": usable_cents,
            "currency": currency,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        team_cents = d.pop("team_cents")

        promo_cents = d.pop("promo_cents")

        own_cents = d.pop("own_cents")

        usable_cents = d.pop("usable_cents")

        currency = d.pop("currency")

        me_balance = cls(
            team_cents=team_cents,
            promo_cents=promo_cents,
            own_cents=own_cents,
            usable_cents=usable_cents,
            currency=currency,
        )


        me_balance.additional_properties = d
        return me_balance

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
