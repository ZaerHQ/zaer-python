from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.score_part import ScorePart
from typing import cast






T = TypeVar("T", bound="ScorePartView")



@_attrs_define
class ScorePartView:
    """ 
        Attributes:
            part (ScorePart):
            kept (float | None): Null when the part is a range (`how_the_visit_felt`).
            kept_low (float):
            kept_high (float):
            most (int):
     """

    part: ScorePart
    kept: float | None
    kept_low: float
    kept_high: float
    most: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        part = self.part.value

        kept: float | None
        kept = self.kept

        kept_low = self.kept_low

        kept_high = self.kept_high

        most = self.most


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "part": part,
            "kept": kept,
            "kept_low": kept_low,
            "kept_high": kept_high,
            "most": most,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        part = ScorePart(d.pop("part"))




        def _parse_kept(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        kept = _parse_kept(d.pop("kept"))


        kept_low = d.pop("kept_low")

        kept_high = d.pop("kept_high")

        most = d.pop("most")

        score_part_view = cls(
            part=part,
            kept=kept,
            kept_low=kept_low,
            kept_high=kept_high,
            most=most,
        )


        score_part_view.additional_properties = d
        return score_part_view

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
