from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="LiveAudience")



@_attrs_define
class LiveAudience:
    """ 
        Attributes:
            visits (int):
            returning_share (float | None):
            usual_time_ms (float | None):
            left_fast_share (float | None):
            by_day (list[Any]): Each day's visits with the notes of that day.
            devices (list[Any]):
            languages (list[Any]):
            new_or_returning (Any):
            consent (Any):
            sources (list[Any]):
            ai_tools (Any | None):
            landing (list[Any]):
            language_gap (Any):
            zoomed_groups (list[Any]):
     """

    visits: int
    returning_share: float | None
    usual_time_ms: float | None
    left_fast_share: float | None
    by_day: list[Any]
    devices: list[Any]
    languages: list[Any]
    new_or_returning: Any
    consent: Any
    sources: list[Any]
    ai_tools: Any | None
    landing: list[Any]
    language_gap: Any
    zoomed_groups: list[Any]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        visits = self.visits

        returning_share: float | None
        returning_share = self.returning_share

        usual_time_ms: float | None
        usual_time_ms = self.usual_time_ms

        left_fast_share: float | None
        left_fast_share = self.left_fast_share

        by_day = self.by_day



        devices = self.devices



        languages = self.languages



        new_or_returning = self.new_or_returning

        consent = self.consent

        sources = self.sources



        ai_tools: Any | None
        ai_tools = self.ai_tools

        landing = self.landing



        language_gap = self.language_gap

        zoomed_groups = self.zoomed_groups




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "visits": visits,
            "returning_share": returning_share,
            "usual_time_ms": usual_time_ms,
            "left_fast_share": left_fast_share,
            "by_day": by_day,
            "devices": devices,
            "languages": languages,
            "new_or_returning": new_or_returning,
            "consent": consent,
            "sources": sources,
            "ai_tools": ai_tools,
            "landing": landing,
            "language_gap": language_gap,
            "zoomed_groups": zoomed_groups,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        visits = d.pop("visits")

        def _parse_returning_share(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        returning_share = _parse_returning_share(d.pop("returning_share"))


        def _parse_usual_time_ms(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        usual_time_ms = _parse_usual_time_ms(d.pop("usual_time_ms"))


        def _parse_left_fast_share(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        left_fast_share = _parse_left_fast_share(d.pop("left_fast_share"))


        by_day = cast(list[Any], d.pop("by_day"))


        devices = cast(list[Any], d.pop("devices"))


        languages = cast(list[Any], d.pop("languages"))


        new_or_returning = d.pop("new_or_returning")

        consent = d.pop("consent")

        sources = cast(list[Any], d.pop("sources"))


        def _parse_ai_tools(data: object) -> Any | None:
            if data is None:
                return data
            return cast(Any | None, data)

        ai_tools = _parse_ai_tools(d.pop("ai_tools"))


        landing = cast(list[Any], d.pop("landing"))


        language_gap = d.pop("language_gap")

        zoomed_groups = cast(list[Any], d.pop("zoomed_groups"))


        live_audience = cls(
            visits=visits,
            returning_share=returning_share,
            usual_time_ms=usual_time_ms,
            left_fast_share=left_fast_share,
            by_day=by_day,
            devices=devices,
            languages=languages,
            new_or_returning=new_or_returning,
            consent=consent,
            sources=sources,
            ai_tools=ai_tools,
            landing=landing,
            language_gap=language_gap,
            zoomed_groups=zoomed_groups,
        )


        live_audience.additional_properties = d
        return live_audience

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
