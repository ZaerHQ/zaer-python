from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.access import Access
from ..models.no_score import NoScore
from ..models.refusal import Refusal
from ..models.run_failure import RunFailure
from ..models.run_kind import RunKind
from ..models.run_state import RunState
from ..models.run_status import RunStatus
from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.design import Design
  from ..models.draft import Draft
  from ..models.from_live import FromLive
  from ..models.issue_brief import IssueBrief
  from ..models.notice import Notice
  from ..models.price import Price
  from ..models.progress import Progress
  from ..models.run_started_by import RunStartedBy
  from ..models.run_visitors import RunVisitors
  from ..models.score import Score





T = TypeVar("T", bound="Run")



@_attrs_define
class Run:
    """ A run: a draft, going, or ended. `note`: a fixed line on how far to trust it; show it unchanged.

        Attributes:
            id (str): `run_...`
            kind (RunKind):
            state (RunState):
            status (RunStatus):
            address (str):
            site (str):
            goal (None | str):
            access (Access):
            visitors (RunVisitors):
            test_account (bool):
            keep_pictures_inside (bool):
            score (None | Score):
            no_score (None | NoScore):
            progress (None | Progress): Queued, running, reviewing.
            draft (Draft | None): Draft, cancelled, expired.
            failure (None | RunFailure):
            refusal (None | Refusal):
            counts (bool):
            notices (list[Notice]):
            price (Price):
            started_by (RunStartedBy):
            again_of (None | str):
            from_live (FromLive | None):
            created_at (datetime.datetime):
            started_at (datetime.datetime | None):
            updated_at (datetime.datetime):
            finished_at (datetime.datetime | None):
            report_url (str):
            warnings (list[str]):
            note (str):
            top_issues (list[IssueBrief] | None | Unset): At most 5 of the counted issues, in the report's order. One run's
                read only, once it has a report: never in a list.
            wins (int | None | Unset): What worked: how many. One run's read only, as `top_issues`.
            design (Design | None | Unset): A design run's screens (kind design).
     """

    id: str
    kind: RunKind
    state: RunState
    status: RunStatus
    address: str
    site: str
    goal: None | str
    access: Access
    visitors: RunVisitors
    test_account: bool
    keep_pictures_inside: bool
    score: None | Score
    no_score: None | NoScore
    progress: None | Progress
    draft: Draft | None
    failure: None | RunFailure
    refusal: None | Refusal
    counts: bool
    notices: list[Notice]
    price: Price
    started_by: RunStartedBy
    again_of: None | str
    from_live: FromLive | None
    created_at: datetime.datetime
    started_at: datetime.datetime | None
    updated_at: datetime.datetime
    finished_at: datetime.datetime | None
    report_url: str
    warnings: list[str]
    note: str
    top_issues: list[IssueBrief] | None | Unset = UNSET
    wins: int | None | Unset = UNSET
    design: Design | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.design import Design # noqa: PLC0415
        from ..models.draft import Draft # noqa: PLC0415
        from ..models.from_live import FromLive # noqa: PLC0415
        from ..models.issue_brief import IssueBrief # noqa: PLC0415
        from ..models.notice import Notice # noqa: PLC0415
        from ..models.price import Price # noqa: PLC0415
        from ..models.progress import Progress # noqa: PLC0415
        from ..models.run_started_by import RunStartedBy # noqa: PLC0415
        from ..models.run_visitors import RunVisitors # noqa: PLC0415
        from ..models.score import Score # noqa: PLC0415
        id = self.id

        kind = self.kind.value

        state = self.state.value

        status = self.status.value

        address = self.address

        site = self.site

        goal: None | str
        goal = self.goal

        access = self.access.value

        visitors = self.visitors.to_dict()

        test_account = self.test_account

        keep_pictures_inside = self.keep_pictures_inside

        score: dict[str, Any] | None
        if isinstance(self.score, Score):
            score = self.score.to_dict()
        else:
            score = self.score

        no_score: None | str
        if isinstance(self.no_score, NoScore):
            no_score = self.no_score.value
        else:
            no_score = self.no_score

        progress: dict[str, Any] | None
        if isinstance(self.progress, Progress):
            progress = self.progress.to_dict()
        else:
            progress = self.progress

        draft: dict[str, Any] | None
        if isinstance(self.draft, Draft):
            draft = self.draft.to_dict()
        else:
            draft = self.draft

        failure: None | str
        if isinstance(self.failure, RunFailure):
            failure = self.failure.value
        else:
            failure = self.failure

        refusal: None | str
        if isinstance(self.refusal, Refusal):
            refusal = self.refusal.value
        else:
            refusal = self.refusal

        counts = self.counts

        notices = []
        for notices_item_data in self.notices:
            notices_item = notices_item_data.to_dict()
            notices.append(notices_item)



        price = self.price.to_dict()

        started_by = self.started_by.to_dict()

        again_of: None | str
        again_of = self.again_of

        from_live: dict[str, Any] | None
        if isinstance(self.from_live, FromLive):
            from_live = self.from_live.to_dict()
        else:
            from_live = self.from_live

        created_at = self.created_at.isoformat()

        started_at: None | str
        if isinstance(self.started_at, datetime.datetime):
            started_at = self.started_at.isoformat()
        else:
            started_at = self.started_at

        updated_at = self.updated_at.isoformat()

        finished_at: None | str
        if isinstance(self.finished_at, datetime.datetime):
            finished_at = self.finished_at.isoformat()
        else:
            finished_at = self.finished_at

        report_url = self.report_url

        warnings = self.warnings



        note = self.note

        top_issues: list[dict[str, Any]] | None | Unset
        if isinstance(self.top_issues, Unset):
            top_issues = UNSET
        elif isinstance(self.top_issues, list):
            top_issues = []
            for top_issues_type_0_item_data in self.top_issues:
                top_issues_type_0_item = top_issues_type_0_item_data.to_dict()
                top_issues.append(top_issues_type_0_item)


        else:
            top_issues = self.top_issues

        wins: int | None | Unset
        if isinstance(self.wins, Unset):
            wins = UNSET
        else:
            wins = self.wins

        design: dict[str, Any] | None | Unset
        if isinstance(self.design, Unset):
            design = UNSET
        elif isinstance(self.design, Design):
            design = self.design.to_dict()
        else:
            design = self.design


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "kind": kind,
            "state": state,
            "status": status,
            "address": address,
            "site": site,
            "goal": goal,
            "access": access,
            "visitors": visitors,
            "test_account": test_account,
            "keep_pictures_inside": keep_pictures_inside,
            "score": score,
            "no_score": no_score,
            "progress": progress,
            "draft": draft,
            "failure": failure,
            "refusal": refusal,
            "counts": counts,
            "notices": notices,
            "price": price,
            "started_by": started_by,
            "again_of": again_of,
            "from_live": from_live,
            "created_at": created_at,
            "started_at": started_at,
            "updated_at": updated_at,
            "finished_at": finished_at,
            "report_url": report_url,
            "warnings": warnings,
            "note": note,
        })
        if top_issues is not UNSET:
            field_dict["top_issues"] = top_issues
        if wins is not UNSET:
            field_dict["wins"] = wins
        if design is not UNSET:
            field_dict["design"] = design

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.design import Design # noqa: PLC0415
        from ..models.draft import Draft # noqa: PLC0415
        from ..models.from_live import FromLive # noqa: PLC0415
        from ..models.issue_brief import IssueBrief # noqa: PLC0415
        from ..models.notice import Notice # noqa: PLC0415
        from ..models.price import Price # noqa: PLC0415
        from ..models.progress import Progress # noqa: PLC0415
        from ..models.run_started_by import RunStartedBy # noqa: PLC0415
        from ..models.run_visitors import RunVisitors # noqa: PLC0415
        from ..models.score import Score # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id")

        kind = RunKind(d.pop("kind"))




        state = RunState(d.pop("state"))




        status = RunStatus(d.pop("status"))




        address = d.pop("address")

        site = d.pop("site")

        def _parse_goal(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        goal = _parse_goal(d.pop("goal"))


        access = Access(d.pop("access"))




        visitors = RunVisitors.from_dict(d.pop("visitors"))




        test_account = d.pop("test_account")

        keep_pictures_inside = d.pop("keep_pictures_inside")

        def _parse_score(data: object) -> None | Score:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                score_type_0 = Score.from_dict(data)



                return score_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Score, data)

        score = _parse_score(d.pop("score"))


        def _parse_no_score(data: object) -> None | NoScore:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                no_score_type_0 = NoScore(data)



                return no_score_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | NoScore, data)

        no_score = _parse_no_score(d.pop("no_score"))


        def _parse_progress(data: object) -> None | Progress:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                progress_type_0 = Progress.from_dict(data)



                return progress_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Progress, data)

        progress = _parse_progress(d.pop("progress"))


        def _parse_draft(data: object) -> Draft | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                draft_type_0 = Draft.from_dict(data)



                return draft_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Draft | None, data)

        draft = _parse_draft(d.pop("draft"))


        def _parse_failure(data: object) -> None | RunFailure:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                failure_type_0 = RunFailure(data)



                return failure_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RunFailure, data)

        failure = _parse_failure(d.pop("failure"))


        def _parse_refusal(data: object) -> None | Refusal:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                refusal_type_0 = Refusal(data)



                return refusal_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Refusal, data)

        refusal = _parse_refusal(d.pop("refusal"))


        counts = d.pop("counts")

        notices = []
        _notices = d.pop("notices")
        for notices_item_data in (_notices):
            notices_item = Notice.from_dict(notices_item_data)



            notices.append(notices_item)


        price = Price.from_dict(d.pop("price"))




        started_by = RunStartedBy.from_dict(d.pop("started_by"))




        def _parse_again_of(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        again_of = _parse_again_of(d.pop("again_of"))


        def _parse_from_live(data: object) -> FromLive | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                from_live_type_0 = FromLive.from_dict(data)



                return from_live_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(FromLive | None, data)

        from_live = _parse_from_live(d.pop("from_live"))


        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))




        def _parse_started_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                started_at_type_0 = datetime.datetime.fromisoformat(data)



                return started_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        started_at = _parse_started_at(d.pop("started_at"))


        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))




        def _parse_finished_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                finished_at_type_0 = datetime.datetime.fromisoformat(data)



                return finished_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        finished_at = _parse_finished_at(d.pop("finished_at"))


        report_url = d.pop("report_url")

        warnings = cast(list[str], d.pop("warnings"))


        note = d.pop("note")

        def _parse_top_issues(data: object) -> list[IssueBrief] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                top_issues_type_0 = []
                _top_issues_type_0 = data
                for top_issues_type_0_item_data in (_top_issues_type_0):
                    top_issues_type_0_item = IssueBrief.from_dict(top_issues_type_0_item_data)



                    top_issues_type_0.append(top_issues_type_0_item)

                return top_issues_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[IssueBrief] | None | Unset, data)

        top_issues = _parse_top_issues(d.pop("top_issues", UNSET))


        def _parse_wins(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        wins = _parse_wins(d.pop("wins", UNSET))


        def _parse_design(data: object) -> Design | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                design_type_0 = Design.from_dict(data)



                return design_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Design | None | Unset, data)

        design = _parse_design(d.pop("design", UNSET))


        run = cls(
            id=id,
            kind=kind,
            state=state,
            status=status,
            address=address,
            site=site,
            goal=goal,
            access=access,
            visitors=visitors,
            test_account=test_account,
            keep_pictures_inside=keep_pictures_inside,
            score=score,
            no_score=no_score,
            progress=progress,
            draft=draft,
            failure=failure,
            refusal=refusal,
            counts=counts,
            notices=notices,
            price=price,
            started_by=started_by,
            again_of=again_of,
            from_live=from_live,
            created_at=created_at,
            started_at=started_at,
            updated_at=updated_at,
            finished_at=finished_at,
            report_url=report_url,
            warnings=warnings,
            note=note,
            top_issues=top_issues,
            wins=wins,
            design=design,
        )


        run.additional_properties = d
        return run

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
