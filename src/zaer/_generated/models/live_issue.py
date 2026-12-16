from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.fix_check import FixCheck
from ..models.live_issue_status import LiveIssueStatus
from ..models.severity import Severity
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="LiveIssue")



@_attrs_define
class LiveIssue:
    """ A real-visitor issue on the site. `reason`, `how_to_fix`, `research` are Pro; a Free site gets counts.

        Attributes:
            id (None | str): `lis_...`; null on a Free site's counts.
            kind (None | str): The kind of trouble the visits show, as a code (`form_trouble`).
            page_type (None | str):
            path (None | str):
            element (None | str):
            severity (None | Severity):
            status (LiveIssueStatus | None):
            visits (int | None):
            visitors (int | None):
            left_after (int | None):
            first_seen_at (datetime.datetime | None):
            last_seen_at (datetime.datetime | None):
            reason (None | str):
            how_to_fix (None | str):
            research (Any | None):
            fix_check (FixCheck | None):
            trend_by_day (list[Any] | Unset): One issue only.
            example_visits (list[Any] | Unset): One issue only.
            runs (list[Any] | Unset): One issue only.
            prompt (None | str | Unset): One issue only: the fix in words for an AI tool.
     """

    id: None | str
    kind: None | str
    page_type: None | str
    path: None | str
    element: None | str
    severity: None | Severity
    status: LiveIssueStatus | None
    visits: int | None
    visitors: int | None
    left_after: int | None
    first_seen_at: datetime.datetime | None
    last_seen_at: datetime.datetime | None
    reason: None | str
    how_to_fix: None | str
    research: Any | None
    fix_check: FixCheck | None
    trend_by_day: list[Any] | Unset = UNSET
    example_visits: list[Any] | Unset = UNSET
    runs: list[Any] | Unset = UNSET
    prompt: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id: None | str
        id = self.id

        kind: None | str
        kind = self.kind

        page_type: None | str
        page_type = self.page_type

        path: None | str
        path = self.path

        element: None | str
        element = self.element

        severity: None | str
        if isinstance(self.severity, Severity):
            severity = self.severity.value
        else:
            severity = self.severity

        status: None | str
        if isinstance(self.status, LiveIssueStatus):
            status = self.status.value
        else:
            status = self.status

        visits: int | None
        visits = self.visits

        visitors: int | None
        visitors = self.visitors

        left_after: int | None
        left_after = self.left_after

        first_seen_at: None | str
        if isinstance(self.first_seen_at, datetime.datetime):
            first_seen_at = self.first_seen_at.isoformat()
        else:
            first_seen_at = self.first_seen_at

        last_seen_at: None | str
        if isinstance(self.last_seen_at, datetime.datetime):
            last_seen_at = self.last_seen_at.isoformat()
        else:
            last_seen_at = self.last_seen_at

        reason: None | str
        reason = self.reason

        how_to_fix: None | str
        how_to_fix = self.how_to_fix

        research: Any | None
        research = self.research

        fix_check: None | str
        if isinstance(self.fix_check, FixCheck):
            fix_check = self.fix_check.value
        else:
            fix_check = self.fix_check

        trend_by_day: list[Any] | Unset = UNSET
        if not isinstance(self.trend_by_day, Unset):
            trend_by_day = self.trend_by_day



        example_visits: list[Any] | Unset = UNSET
        if not isinstance(self.example_visits, Unset):
            example_visits = self.example_visits



        runs: list[Any] | Unset = UNSET
        if not isinstance(self.runs, Unset):
            runs = self.runs



        prompt: None | str | Unset
        if isinstance(self.prompt, Unset):
            prompt = UNSET
        else:
            prompt = self.prompt


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "kind": kind,
            "page_type": page_type,
            "path": path,
            "element": element,
            "severity": severity,
            "status": status,
            "visits": visits,
            "visitors": visitors,
            "left_after": left_after,
            "first_seen_at": first_seen_at,
            "last_seen_at": last_seen_at,
            "reason": reason,
            "how_to_fix": how_to_fix,
            "research": research,
            "fix_check": fix_check,
        })
        if trend_by_day is not UNSET:
            field_dict["trend_by_day"] = trend_by_day
        if example_visits is not UNSET:
            field_dict["example_visits"] = example_visits
        if runs is not UNSET:
            field_dict["runs"] = runs
        if prompt is not UNSET:
            field_dict["prompt"] = prompt

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        id = _parse_id(d.pop("id"))


        def _parse_kind(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        kind = _parse_kind(d.pop("kind"))


        def _parse_page_type(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        page_type = _parse_page_type(d.pop("page_type"))


        def _parse_path(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        path = _parse_path(d.pop("path"))


        def _parse_element(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        element = _parse_element(d.pop("element"))


        def _parse_severity(data: object) -> None | Severity:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                severity_type_0 = Severity(data)



                return severity_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Severity, data)

        severity = _parse_severity(d.pop("severity"))


        def _parse_status(data: object) -> LiveIssueStatus | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                status_type_0 = LiveIssueStatus(data)



                return status_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LiveIssueStatus | None, data)

        status = _parse_status(d.pop("status"))


        def _parse_visits(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        visits = _parse_visits(d.pop("visits"))


        def _parse_visitors(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        visitors = _parse_visitors(d.pop("visitors"))


        def _parse_left_after(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        left_after = _parse_left_after(d.pop("left_after"))


        def _parse_first_seen_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                first_seen_at_type_0 = datetime.datetime.fromisoformat(data)



                return first_seen_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        first_seen_at = _parse_first_seen_at(d.pop("first_seen_at"))


        def _parse_last_seen_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_seen_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_seen_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_seen_at = _parse_last_seen_at(d.pop("last_seen_at"))


        def _parse_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reason = _parse_reason(d.pop("reason"))


        def _parse_how_to_fix(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        how_to_fix = _parse_how_to_fix(d.pop("how_to_fix"))


        def _parse_research(data: object) -> Any | None:
            if data is None:
                return data
            return cast(Any | None, data)

        research = _parse_research(d.pop("research"))


        def _parse_fix_check(data: object) -> FixCheck | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                fix_check_type_0 = FixCheck(data)



                return fix_check_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(FixCheck | None, data)

        fix_check = _parse_fix_check(d.pop("fix_check"))


        trend_by_day = cast(list[Any], d.pop("trend_by_day", UNSET))


        example_visits = cast(list[Any], d.pop("example_visits", UNSET))


        runs = cast(list[Any], d.pop("runs", UNSET))


        def _parse_prompt(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prompt = _parse_prompt(d.pop("prompt", UNSET))


        live_issue = cls(
            id=id,
            kind=kind,
            page_type=page_type,
            path=path,
            element=element,
            severity=severity,
            status=status,
            visits=visits,
            visitors=visitors,
            left_after=left_after,
            first_seen_at=first_seen_at,
            last_seen_at=last_seen_at,
            reason=reason,
            how_to_fix=how_to_fix,
            research=research,
            fix_check=fix_check,
            trend_by_day=trend_by_day,
            example_visits=example_visits,
            runs=runs,
            prompt=prompt,
        )


        live_issue.additional_properties = d
        return live_issue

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
