from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.stopped_by import StoppedBy
from ..models.visitor_outcome import VisitorOutcome
from typing import cast






T = TypeVar("T", bound="VisitorFinishedData")



@_attrs_define
class VisitorFinishedData:
    """ 
        Attributes:
            run_id (str):
            visitor_id (str):
            outcome (VisitorOutcome):
            stopped_by (None | StoppedBy):
            done (int):
            asked (int):
     """

    run_id: str
    visitor_id: str
    outcome: VisitorOutcome
    stopped_by: None | StoppedBy
    done: int
    asked: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        run_id = self.run_id

        visitor_id = self.visitor_id

        outcome = self.outcome.value

        stopped_by: None | str
        if isinstance(self.stopped_by, StoppedBy):
            stopped_by = self.stopped_by.value
        else:
            stopped_by = self.stopped_by

        done = self.done

        asked = self.asked


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "run_id": run_id,
            "visitor_id": visitor_id,
            "outcome": outcome,
            "stopped_by": stopped_by,
            "done": done,
            "asked": asked,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        run_id = d.pop("run_id")

        visitor_id = d.pop("visitor_id")

        outcome = VisitorOutcome(d.pop("outcome"))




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


        done = d.pop("done")

        asked = d.pop("asked")

        visitor_finished_data = cls(
            run_id=run_id,
            visitor_id=visitor_id,
            outcome=outcome,
            stopped_by=stopped_by,
            done=done,
            asked=asked,
        )


        visitor_finished_data.additional_properties = d
        return visitor_finished_data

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
