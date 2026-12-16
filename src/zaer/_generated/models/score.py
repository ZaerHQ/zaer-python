from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.band import Band
from typing import cast

if TYPE_CHECKING:
  from ..models.score_part_view import ScorePartView





T = TypeVar("T", bound="Score")



@_attrs_define
class Score:
    """ 
        Attributes:
            value (int):
            low (int):
            high (int):
            band (Band):
            text (str): "65 · 63 to 66 · Needs work"
            previous (int | None):
            change (int | None):
            visits (int):
            parts (list[ScorePartView]):
     """

    value: int
    low: int
    high: int
    band: Band
    text: str
    previous: int | None
    change: int | None
    visits: int
    parts: list[ScorePartView]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.score_part_view import ScorePartView # noqa: PLC0415
        value = self.value

        low = self.low

        high = self.high

        band = self.band.value

        text = self.text

        previous: int | None
        previous = self.previous

        change: int | None
        change = self.change

        visits = self.visits

        parts = []
        for parts_item_data in self.parts:
            parts_item = parts_item_data.to_dict()
            parts.append(parts_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "value": value,
            "low": low,
            "high": high,
            "band": band,
            "text": text,
            "previous": previous,
            "change": change,
            "visits": visits,
            "parts": parts,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.score_part_view import ScorePartView # noqa: PLC0415
        d = dict(src_dict)
        value = d.pop("value")

        low = d.pop("low")

        high = d.pop("high")

        band = Band(d.pop("band"))




        text = d.pop("text")

        def _parse_previous(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        previous = _parse_previous(d.pop("previous"))


        def _parse_change(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        change = _parse_change(d.pop("change"))


        visits = d.pop("visits")

        parts = []
        _parts = d.pop("parts")
        for parts_item_data in (_parts):
            parts_item = ScorePartView.from_dict(parts_item_data)



            parts.append(parts_item)


        score = cls(
            value=value,
            low=low,
            high=high,
            band=band,
            text=text,
            previous=previous,
            change=change,
            visits=visits,
            parts=parts,
        )


        score.additional_properties = d
        return score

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
