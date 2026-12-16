from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="TeamSpending")



@_attrs_define
class TeamSpending:
    """ 
        Attributes:
            members_may_spend (bool):
            cap_cents (int | None):
            spent_cents (int):
     """

    members_may_spend: bool
    cap_cents: int | None
    spent_cents: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        members_may_spend = self.members_may_spend

        cap_cents: int | None
        cap_cents = self.cap_cents

        spent_cents = self.spent_cents


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "members_may_spend": members_may_spend,
            "cap_cents": cap_cents,
            "spent_cents": spent_cents,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        members_may_spend = d.pop("members_may_spend")

        def _parse_cap_cents(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        cap_cents = _parse_cap_cents(d.pop("cap_cents"))


        spent_cents = d.pop("spent_cents")

        team_spending = cls(
            members_may_spend=members_may_spend,
            cap_cents=cap_cents,
            spent_cents=spent_cents,
        )


        team_spending.additional_properties = d
        return team_spending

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
