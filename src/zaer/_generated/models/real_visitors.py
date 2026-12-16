from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.matched_by import MatchedBy
from typing import cast






T = TypeVar("T", bound="RealVisitors")



@_attrs_define
class RealVisitors:
    """ `note`: "A match is a best guess: open both to be sure."

        Attributes:
            issue_id (None | str): `lis_...`: the site's issue it matches, to open beside the run's. Null: page only.
            matched_visits (int):
            reached (int):
            left_after (int):
            matched_by (MatchedBy): How real visits were matched to a simulated issue.
            note (str):
     """

    issue_id: None | str
    matched_visits: int
    reached: int
    left_after: int
    matched_by: MatchedBy
    note: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        issue_id: None | str
        issue_id = self.issue_id

        matched_visits = self.matched_visits

        reached = self.reached

        left_after = self.left_after

        matched_by = self.matched_by.value

        note = self.note


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "issue_id": issue_id,
            "matched_visits": matched_visits,
            "reached": reached,
            "left_after": left_after,
            "matched_by": matched_by,
            "note": note,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_issue_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        issue_id = _parse_issue_id(d.pop("issue_id"))


        matched_visits = d.pop("matched_visits")

        reached = d.pop("reached")

        left_after = d.pop("left_after")

        matched_by = MatchedBy(d.pop("matched_by"))




        note = d.pop("note")

        real_visitors = cls(
            issue_id=issue_id,
            matched_visits=matched_visits,
            reached=reached,
            left_after=left_after,
            matched_by=matched_by,
            note=note,
        )


        real_visitors.additional_properties = d
        return real_visitors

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
