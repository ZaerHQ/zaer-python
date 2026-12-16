from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.cant_start import CantStart
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.estimate import Estimate
  from ..models.quote import Quote





T = TypeVar("T", bound="Draft")



@_attrs_define
class Draft:
    """ 
        Attributes:
            can_start (bool):
            cant_start (list[CantStart]):
            price (Quote):
            cap_left_cents (int):
            goals_used (bool):
            password_needed (bool):
            expires_at (datetime.datetime):
            draft_url (str):
            estimate (Estimate):
     """

    can_start: bool
    cant_start: list[CantStart]
    price: Quote
    cap_left_cents: int
    goals_used: bool
    password_needed: bool
    expires_at: datetime.datetime
    draft_url: str
    estimate: Estimate
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.estimate import Estimate # noqa: PLC0415
        from ..models.quote import Quote # noqa: PLC0415
        can_start = self.can_start

        cant_start = []
        for cant_start_item_data in self.cant_start:
            cant_start_item = cant_start_item_data.value
            cant_start.append(cant_start_item)



        price = self.price.to_dict()

        cap_left_cents = self.cap_left_cents

        goals_used = self.goals_used

        password_needed = self.password_needed

        expires_at = self.expires_at.isoformat()

        draft_url = self.draft_url

        estimate = self.estimate.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "can_start": can_start,
            "cant_start": cant_start,
            "price": price,
            "cap_left_cents": cap_left_cents,
            "goals_used": goals_used,
            "password_needed": password_needed,
            "expires_at": expires_at,
            "draft_url": draft_url,
            "estimate": estimate,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.estimate import Estimate # noqa: PLC0415
        from ..models.quote import Quote # noqa: PLC0415
        d = dict(src_dict)
        can_start = d.pop("can_start")

        cant_start = []
        _cant_start = d.pop("cant_start")
        for cant_start_item_data in (_cant_start):
            cant_start_item = CantStart(cant_start_item_data)



            cant_start.append(cant_start_item)


        price = Quote.from_dict(d.pop("price"))




        cap_left_cents = d.pop("cap_left_cents")

        goals_used = d.pop("goals_used")

        password_needed = d.pop("password_needed")

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))




        draft_url = d.pop("draft_url")

        estimate = Estimate.from_dict(d.pop("estimate"))




        draft = cls(
            can_start=can_start,
            cant_start=cant_start,
            price=price,
            cap_left_cents=cap_left_cents,
            goals_used=goals_used,
            password_needed=password_needed,
            expires_at=expires_at,
            draft_url=draft_url,
            estimate=estimate,
        )


        draft.additional_properties = d
        return draft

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
