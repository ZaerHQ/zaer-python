from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.feeling import Feeling






T = TypeVar("T", bound="FeelingLine")



@_attrs_define
class FeelingLine:
    """ 
        Attributes:
            feeling (Feeling):
            start (float):
            peak (float):
            peak_step (int):
            end (float):
     """

    feeling: Feeling
    start: float
    peak: float
    peak_step: int
    end: float
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        feeling = self.feeling.value

        start = self.start

        peak = self.peak

        peak_step = self.peak_step

        end = self.end


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "feeling": feeling,
            "start": start,
            "peak": peak,
            "peak_step": peak_step,
            "end": end,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        feeling = Feeling(d.pop("feeling"))




        start = d.pop("start")

        peak = d.pop("peak")

        peak_step = d.pop("peak_step")

        end = d.pop("end")

        feeling_line = cls(
            feeling=feeling,
            start=start,
            peak=peak,
            peak_step=peak_step,
            end=end,
        )


        feeling_line.additional_properties = d
        return feeling_line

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
