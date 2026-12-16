from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="Price")



@_attrs_define
class Price:
    """ 
        Attributes:
            price_cents (int):
            discount_cents (int):
            charged_cents (int):
            returned_cents (int):
            returned_visitors (int):
            from_team_cents (int):
            from_promo_cents (int):
            from_own_cents (int):
            currency (str):
     """

    price_cents: int
    discount_cents: int
    charged_cents: int
    returned_cents: int
    returned_visitors: int
    from_team_cents: int
    from_promo_cents: int
    from_own_cents: int
    currency: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        price_cents = self.price_cents

        discount_cents = self.discount_cents

        charged_cents = self.charged_cents

        returned_cents = self.returned_cents

        returned_visitors = self.returned_visitors

        from_team_cents = self.from_team_cents

        from_promo_cents = self.from_promo_cents

        from_own_cents = self.from_own_cents

        currency = self.currency


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "price_cents": price_cents,
            "discount_cents": discount_cents,
            "charged_cents": charged_cents,
            "returned_cents": returned_cents,
            "returned_visitors": returned_visitors,
            "from_team_cents": from_team_cents,
            "from_promo_cents": from_promo_cents,
            "from_own_cents": from_own_cents,
            "currency": currency,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        price_cents = d.pop("price_cents")

        discount_cents = d.pop("discount_cents")

        charged_cents = d.pop("charged_cents")

        returned_cents = d.pop("returned_cents")

        returned_visitors = d.pop("returned_visitors")

        from_team_cents = d.pop("from_team_cents")

        from_promo_cents = d.pop("from_promo_cents")

        from_own_cents = d.pop("from_own_cents")

        currency = d.pop("currency")

        price = cls(
            price_cents=price_cents,
            discount_cents=discount_cents,
            charged_cents=charged_cents,
            returned_cents=returned_cents,
            returned_visitors=returned_visitors,
            from_team_cents=from_team_cents,
            from_promo_cents=from_promo_cents,
            from_own_cents=from_own_cents,
            currency=currency,
        )


        price.additional_properties = d
        return price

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
