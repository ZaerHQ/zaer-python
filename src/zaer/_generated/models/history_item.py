from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.no_score import NoScore
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.score import Score





T = TypeVar("T", bound="HistoryItem")



@_attrs_define
class HistoryItem:
    """ 
        Attributes:
            run_id (str):
            goal (None | str):
            created_at (datetime.datetime):
            state (str):
            score (None | Score):
            no_score (None | NoScore):
     """

    run_id: str
    goal: None | str
    created_at: datetime.datetime
    state: str
    score: None | Score
    no_score: None | NoScore
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.score import Score # noqa: PLC0415
        run_id = self.run_id

        goal: None | str
        goal = self.goal

        created_at = self.created_at.isoformat()

        state = self.state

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


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "run_id": run_id,
            "goal": goal,
            "created_at": created_at,
            "state": state,
            "score": score,
            "no_score": no_score,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.score import Score # noqa: PLC0415
        d = dict(src_dict)
        run_id = d.pop("run_id")

        def _parse_goal(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        goal = _parse_goal(d.pop("goal"))


        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))




        state = d.pop("state")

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


        history_item = cls(
            run_id=run_id,
            goal=goal,
            created_at=created_at,
            state=state,
            score=score,
            no_score=no_score,
        )


        history_item.additional_properties = d
        return history_item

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
