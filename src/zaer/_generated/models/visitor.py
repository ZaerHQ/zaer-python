from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.device import Device
from ..models.gender import Gender
from ..models.stopped_by import StoppedBy
from ..models.visitor_outcome import VisitorOutcome
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.feeling_line import FeelingLine
  from ..models.first_impression import FirstImpression
  from ..models.goal_part import GoalPart
  from ..models.interview import Interview
  from ..models.key_moment import KeyMoment
  from ..models.screen_size import ScreenSize
  from ..models.step_text import StepText
  from ..models.traits import Traits
  from ..models.visitor_issue_ref import VisitorIssueRef





T = TypeVar("T", bound="Visitor")



@_attrs_define
class Visitor:
    """ One simulated visitor. `note`: "These feelings are a model's estimate, not a real person's."

        Attributes:
            id (str): `vis_...`
            url (str):
            name (str):
            name_ar (None | str):
            age (int):
            role (str):
            device (Device | None):
            languages (list[str]):
            gender (Gender | None):
            screen (None | ScreenSize):
            outcome (None | VisitorOutcome):
            stopped_by (None | StoppedBy):
            reason (None | str):
            parts_done (int):
            parts_total (int):
            counts_for_goal (bool):
            steps (int):
            time_ms (float | None):
            issues (list[VisitorIssueRef]):
            key_moments (list[KeyMoment]):
            note (str):
            backstory (None | str | Unset):
            description (None | str | Unset):
            traits (None | Traits | Unset):
            goal_parts (list[GoalPart] | Unset):
            feelings (list[FeelingLine] | Unset):
            first_impression (FirstImpression | None | Unset):
            most_frustrated (None | StepText | Unset):
            rating (float | None | Unset):
            would_return (bool | None | Unset):
            why_return (None | str | Unset):
            interview (Interview | None | Unset):
     """

    id: str
    url: str
    name: str
    name_ar: None | str
    age: int
    role: str
    device: Device | None
    languages: list[str]
    gender: Gender | None
    screen: None | ScreenSize
    outcome: None | VisitorOutcome
    stopped_by: None | StoppedBy
    reason: None | str
    parts_done: int
    parts_total: int
    counts_for_goal: bool
    steps: int
    time_ms: float | None
    issues: list[VisitorIssueRef]
    key_moments: list[KeyMoment]
    note: str
    backstory: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    traits: None | Traits | Unset = UNSET
    goal_parts: list[GoalPart] | Unset = UNSET
    feelings: list[FeelingLine] | Unset = UNSET
    first_impression: FirstImpression | None | Unset = UNSET
    most_frustrated: None | StepText | Unset = UNSET
    rating: float | None | Unset = UNSET
    would_return: bool | None | Unset = UNSET
    why_return: None | str | Unset = UNSET
    interview: Interview | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.feeling_line import FeelingLine # noqa: PLC0415
        from ..models.first_impression import FirstImpression # noqa: PLC0415
        from ..models.goal_part import GoalPart # noqa: PLC0415
        from ..models.interview import Interview # noqa: PLC0415
        from ..models.key_moment import KeyMoment # noqa: PLC0415
        from ..models.screen_size import ScreenSize # noqa: PLC0415
        from ..models.step_text import StepText # noqa: PLC0415
        from ..models.traits import Traits # noqa: PLC0415
        from ..models.visitor_issue_ref import VisitorIssueRef # noqa: PLC0415
        id = self.id

        url = self.url

        name = self.name

        name_ar: None | str
        name_ar = self.name_ar

        age = self.age

        role = self.role

        device: None | str
        if isinstance(self.device, Device):
            device = self.device.value
        else:
            device = self.device

        languages = self.languages



        gender: None | str
        if isinstance(self.gender, Gender):
            gender = self.gender.value
        else:
            gender = self.gender

        screen: dict[str, Any] | None
        if isinstance(self.screen, ScreenSize):
            screen = self.screen.to_dict()
        else:
            screen = self.screen

        outcome: None | str
        if isinstance(self.outcome, VisitorOutcome):
            outcome = self.outcome.value
        else:
            outcome = self.outcome

        stopped_by: None | str
        if isinstance(self.stopped_by, StoppedBy):
            stopped_by = self.stopped_by.value
        else:
            stopped_by = self.stopped_by

        reason: None | str
        reason = self.reason

        parts_done = self.parts_done

        parts_total = self.parts_total

        counts_for_goal = self.counts_for_goal

        steps = self.steps

        time_ms: float | None
        time_ms = self.time_ms

        issues = []
        for issues_item_data in self.issues:
            issues_item = issues_item_data.to_dict()
            issues.append(issues_item)



        key_moments = []
        for key_moments_item_data in self.key_moments:
            key_moments_item = key_moments_item_data.to_dict()
            key_moments.append(key_moments_item)



        note = self.note

        backstory: None | str | Unset
        if isinstance(self.backstory, Unset):
            backstory = UNSET
        else:
            backstory = self.backstory

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        traits: dict[str, Any] | None | Unset
        if isinstance(self.traits, Unset):
            traits = UNSET
        elif isinstance(self.traits, Traits):
            traits = self.traits.to_dict()
        else:
            traits = self.traits

        goal_parts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.goal_parts, Unset):
            goal_parts = []
            for goal_parts_item_data in self.goal_parts:
                goal_parts_item = goal_parts_item_data.to_dict()
                goal_parts.append(goal_parts_item)



        feelings: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.feelings, Unset):
            feelings = []
            for feelings_item_data in self.feelings:
                feelings_item = feelings_item_data.to_dict()
                feelings.append(feelings_item)



        first_impression: dict[str, Any] | None | Unset
        if isinstance(self.first_impression, Unset):
            first_impression = UNSET
        elif isinstance(self.first_impression, FirstImpression):
            first_impression = self.first_impression.to_dict()
        else:
            first_impression = self.first_impression

        most_frustrated: dict[str, Any] | None | Unset
        if isinstance(self.most_frustrated, Unset):
            most_frustrated = UNSET
        elif isinstance(self.most_frustrated, StepText):
            most_frustrated = self.most_frustrated.to_dict()
        else:
            most_frustrated = self.most_frustrated

        rating: float | None | Unset
        if isinstance(self.rating, Unset):
            rating = UNSET
        else:
            rating = self.rating

        would_return: bool | None | Unset
        if isinstance(self.would_return, Unset):
            would_return = UNSET
        else:
            would_return = self.would_return

        why_return: None | str | Unset
        if isinstance(self.why_return, Unset):
            why_return = UNSET
        else:
            why_return = self.why_return

        interview: dict[str, Any] | None | Unset
        if isinstance(self.interview, Unset):
            interview = UNSET
        elif isinstance(self.interview, Interview):
            interview = self.interview.to_dict()
        else:
            interview = self.interview


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "url": url,
            "name": name,
            "name_ar": name_ar,
            "age": age,
            "role": role,
            "device": device,
            "languages": languages,
            "gender": gender,
            "screen": screen,
            "outcome": outcome,
            "stopped_by": stopped_by,
            "reason": reason,
            "parts_done": parts_done,
            "parts_total": parts_total,
            "counts_for_goal": counts_for_goal,
            "steps": steps,
            "time_ms": time_ms,
            "issues": issues,
            "key_moments": key_moments,
            "note": note,
        })
        if backstory is not UNSET:
            field_dict["backstory"] = backstory
        if description is not UNSET:
            field_dict["description"] = description
        if traits is not UNSET:
            field_dict["traits"] = traits
        if goal_parts is not UNSET:
            field_dict["goal_parts"] = goal_parts
        if feelings is not UNSET:
            field_dict["feelings"] = feelings
        if first_impression is not UNSET:
            field_dict["first_impression"] = first_impression
        if most_frustrated is not UNSET:
            field_dict["most_frustrated"] = most_frustrated
        if rating is not UNSET:
            field_dict["rating"] = rating
        if would_return is not UNSET:
            field_dict["would_return"] = would_return
        if why_return is not UNSET:
            field_dict["why_return"] = why_return
        if interview is not UNSET:
            field_dict["interview"] = interview

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.feeling_line import FeelingLine # noqa: PLC0415
        from ..models.first_impression import FirstImpression # noqa: PLC0415
        from ..models.goal_part import GoalPart # noqa: PLC0415
        from ..models.interview import Interview # noqa: PLC0415
        from ..models.key_moment import KeyMoment # noqa: PLC0415
        from ..models.screen_size import ScreenSize # noqa: PLC0415
        from ..models.step_text import StepText # noqa: PLC0415
        from ..models.traits import Traits # noqa: PLC0415
        from ..models.visitor_issue_ref import VisitorIssueRef # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id")

        url = d.pop("url")

        name = d.pop("name")

        def _parse_name_ar(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name_ar = _parse_name_ar(d.pop("name_ar"))


        age = d.pop("age")

        role = d.pop("role")

        def _parse_device(data: object) -> Device | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                device_type_0 = Device(data)



                return device_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Device | None, data)

        device = _parse_device(d.pop("device"))


        languages = cast(list[str], d.pop("languages"))


        def _parse_gender(data: object) -> Gender | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                gender_type_0 = Gender(data)



                return gender_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Gender | None, data)

        gender = _parse_gender(d.pop("gender"))


        def _parse_screen(data: object) -> None | ScreenSize:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                screen_type_0 = ScreenSize.from_dict(data)



                return screen_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ScreenSize, data)

        screen = _parse_screen(d.pop("screen"))


        def _parse_outcome(data: object) -> None | VisitorOutcome:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                outcome_type_0 = VisitorOutcome(data)



                return outcome_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | VisitorOutcome, data)

        outcome = _parse_outcome(d.pop("outcome"))


        def _parse_stopped_by(data: object) -> None | StoppedBy:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                stopped_by_type_0 = StoppedBy(data)



                return stopped_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | StoppedBy, data)

        stopped_by = _parse_stopped_by(d.pop("stopped_by"))


        def _parse_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reason = _parse_reason(d.pop("reason"))


        parts_done = d.pop("parts_done")

        parts_total = d.pop("parts_total")

        counts_for_goal = d.pop("counts_for_goal")

        steps = d.pop("steps")

        def _parse_time_ms(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        time_ms = _parse_time_ms(d.pop("time_ms"))


        issues = []
        _issues = d.pop("issues")
        for issues_item_data in (_issues):
            issues_item = VisitorIssueRef.from_dict(issues_item_data)



            issues.append(issues_item)


        key_moments = []
        _key_moments = d.pop("key_moments")
        for key_moments_item_data in (_key_moments):
            key_moments_item = KeyMoment.from_dict(key_moments_item_data)



            key_moments.append(key_moments_item)


        note = d.pop("note")

        def _parse_backstory(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        backstory = _parse_backstory(d.pop("backstory", UNSET))


        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        def _parse_traits(data: object) -> None | Traits | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                traits_type_0 = Traits.from_dict(data)



                return traits_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Traits | Unset, data)

        traits = _parse_traits(d.pop("traits", UNSET))


        _goal_parts = d.pop("goal_parts", UNSET)
        goal_parts: list[GoalPart] | Unset = UNSET
        if _goal_parts is not UNSET:
            goal_parts = []
            for goal_parts_item_data in _goal_parts:
                goal_parts_item = GoalPart.from_dict(goal_parts_item_data)



                goal_parts.append(goal_parts_item)


        _feelings = d.pop("feelings", UNSET)
        feelings: list[FeelingLine] | Unset = UNSET
        if _feelings is not UNSET:
            feelings = []
            for feelings_item_data in _feelings:
                feelings_item = FeelingLine.from_dict(feelings_item_data)



                feelings.append(feelings_item)


        def _parse_first_impression(data: object) -> FirstImpression | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                first_impression_type_0 = FirstImpression.from_dict(data)



                return first_impression_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(FirstImpression | None | Unset, data)

        first_impression = _parse_first_impression(d.pop("first_impression", UNSET))


        def _parse_most_frustrated(data: object) -> None | StepText | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                most_frustrated_type_0 = StepText.from_dict(data)



                return most_frustrated_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | StepText | Unset, data)

        most_frustrated = _parse_most_frustrated(d.pop("most_frustrated", UNSET))


        def _parse_rating(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        rating = _parse_rating(d.pop("rating", UNSET))


        def _parse_would_return(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        would_return = _parse_would_return(d.pop("would_return", UNSET))


        def _parse_why_return(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        why_return = _parse_why_return(d.pop("why_return", UNSET))


        def _parse_interview(data: object) -> Interview | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                interview_type_0 = Interview.from_dict(data)



                return interview_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Interview | None | Unset, data)

        interview = _parse_interview(d.pop("interview", UNSET))


        visitor = cls(
            id=id,
            url=url,
            name=name,
            name_ar=name_ar,
            age=age,
            role=role,
            device=device,
            languages=languages,
            gender=gender,
            screen=screen,
            outcome=outcome,
            stopped_by=stopped_by,
            reason=reason,
            parts_done=parts_done,
            parts_total=parts_total,
            counts_for_goal=counts_for_goal,
            steps=steps,
            time_ms=time_ms,
            issues=issues,
            key_moments=key_moments,
            note=note,
            backstory=backstory,
            description=description,
            traits=traits,
            goal_parts=goal_parts,
            feelings=feelings,
            first_impression=first_impression,
            most_frustrated=most_frustrated,
            rating=rating,
            would_return=would_return,
            why_return=why_return,
            interview=interview,
        )


        visitor.additional_properties = d
        return visitor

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
