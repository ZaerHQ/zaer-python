from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.live_issue import LiveIssue





T = TypeVar("T", bound="LiveAnalysis")



@_attrs_define
class LiveAnalysis:
    """ 
        Attributes:
            score (Any):
            feelings (Any):
            fix_first (list[LiveIssue]):
            changed (list[Any]):
            history (Any):
     """

    score: Any
    feelings: Any
    fix_first: list[LiveIssue]
    changed: list[Any]
    history: Any
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.live_issue import LiveIssue # noqa: PLC0415
        score = self.score

        feelings = self.feelings

        fix_first = []
        for fix_first_item_data in self.fix_first:
            fix_first_item = fix_first_item_data.to_dict()
            fix_first.append(fix_first_item)



        changed = self.changed



        history = self.history


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "score": score,
            "feelings": feelings,
            "fix_first": fix_first,
            "changed": changed,
            "history": history,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.live_issue import LiveIssue # noqa: PLC0415
        d = dict(src_dict)
        score = d.pop("score")

        feelings = d.pop("feelings")

        fix_first = []
        _fix_first = d.pop("fix_first")
        for fix_first_item_data in (_fix_first):
            fix_first_item = LiveIssue.from_dict(fix_first_item_data)



            fix_first.append(fix_first_item)


        changed = cast(list[Any], d.pop("changed"))


        history = d.pop("history")

        live_analysis = cls(
            score=score,
            feelings=feelings,
            fix_first=fix_first,
            changed=changed,
            history=history,
        )


        live_analysis.additional_properties = d
        return live_analysis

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
