from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.compared_issue import ComparedIssue
  from ..models.pair import Pair
  from ..models.run import Run





T = TypeVar("T", bound="Comparison")



@_attrs_define
class Comparison:
    """ `note`: "Each run has fresh visitors, so a few points of movement is noise."

        Attributes:
            before (Run): A run: a draft, going, or ended. `note`: a fixed line on how far to trust it; show it unchanged.
            after (Run): A run: a draft, going, or ended. `note`: a fixed line on how far to trust it; show it unchanged.
            issues (list[ComparedIssue]):
            reached (Pair):
            experience (Pair):
            coming_back (Pair):
            note (str):
     """

    before: Run
    after: Run
    issues: list[ComparedIssue]
    reached: Pair
    experience: Pair
    coming_back: Pair
    note: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.compared_issue import ComparedIssue # noqa: PLC0415
        from ..models.pair import Pair # noqa: PLC0415
        from ..models.run import Run # noqa: PLC0415
        before = self.before.to_dict()

        after = self.after.to_dict()

        issues = []
        for issues_item_data in self.issues:
            issues_item = issues_item_data.to_dict()
            issues.append(issues_item)



        reached = self.reached.to_dict()

        experience = self.experience.to_dict()

        coming_back = self.coming_back.to_dict()

        note = self.note


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "before": before,
            "after": after,
            "issues": issues,
            "reached": reached,
            "experience": experience,
            "coming_back": coming_back,
            "note": note,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.compared_issue import ComparedIssue # noqa: PLC0415
        from ..models.pair import Pair # noqa: PLC0415
        from ..models.run import Run # noqa: PLC0415
        d = dict(src_dict)
        before = Run.from_dict(d.pop("before"))




        after = Run.from_dict(d.pop("after"))




        issues = []
        _issues = d.pop("issues")
        for issues_item_data in (_issues):
            issues_item = ComparedIssue.from_dict(issues_item_data)



            issues.append(issues_item)


        reached = Pair.from_dict(d.pop("reached"))




        experience = Pair.from_dict(d.pop("experience"))




        coming_back = Pair.from_dict(d.pop("coming_back"))




        note = d.pop("note")

        comparison = cls(
            before=before,
            after=after,
            issues=issues,
            reached=reached,
            experience=experience,
            coming_back=coming_back,
            note=note,
        )


        comparison.additional_properties = d
        return comparison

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
