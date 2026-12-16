from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.live_issue import LiveIssue
  from ..models.live_now_parts import LiveNowParts





T = TypeVar("T", bound="LiveOverview")



@_attrs_define
class LiveOverview:
    """ 
        Attributes:
            now (LiveNowParts):
            alerts (list[Any]):
            score (Any | None): Pro: null on a Free site, and named in `pro_only`.
            week_sentences (list[Any]):
            top_issues (list[LiveIssue]):
            pro_only (list[str]): The parts that are null because they are Pro.
     """

    now: LiveNowParts
    alerts: list[Any]
    score: Any | None
    week_sentences: list[Any]
    top_issues: list[LiveIssue]
    pro_only: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.live_issue import LiveIssue # noqa: PLC0415
        from ..models.live_now_parts import LiveNowParts # noqa: PLC0415
        now = self.now.to_dict()

        alerts = self.alerts



        score: Any | None
        score = self.score

        week_sentences = self.week_sentences



        top_issues = []
        for top_issues_item_data in self.top_issues:
            top_issues_item = top_issues_item_data.to_dict()
            top_issues.append(top_issues_item)



        pro_only = self.pro_only




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "now": now,
            "alerts": alerts,
            "score": score,
            "week_sentences": week_sentences,
            "top_issues": top_issues,
            "pro_only": pro_only,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.live_issue import LiveIssue # noqa: PLC0415
        from ..models.live_now_parts import LiveNowParts # noqa: PLC0415
        d = dict(src_dict)
        now = LiveNowParts.from_dict(d.pop("now"))




        alerts = cast(list[Any], d.pop("alerts"))


        def _parse_score(data: object) -> Any | None:
            if data is None:
                return data
            return cast(Any | None, data)

        score = _parse_score(d.pop("score"))


        week_sentences = cast(list[Any], d.pop("week_sentences"))


        top_issues = []
        _top_issues = d.pop("top_issues")
        for top_issues_item_data in (_top_issues):
            top_issues_item = LiveIssue.from_dict(top_issues_item_data)



            top_issues.append(top_issues_item)


        pro_only = cast(list[str], d.pop("pro_only"))


        live_overview = cls(
            now=now,
            alerts=alerts,
            score=score,
            week_sentences=week_sentences,
            top_issues=top_issues,
            pro_only=pro_only,
        )


        live_overview.additional_properties = d
        return live_overview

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
