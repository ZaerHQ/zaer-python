from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="LiveVisit")



@_attrs_define
class LiveVisit:
    """ One visit, by its own id: it names nobody across visits.

        Attributes:
            visit_id (str): `lvi_...`
            country (None | str):
            device (None | str):
            browser (None | str):
            source (None | str):
            visit_number (int | None):
            language (None | str):
            total_ms (int | None):
            active_ms (int | None):
            pages (int):
            ended_how (None | str):
            journey (Any | None):
            events (list[Any] | Unset): One visit only.
     """

    visit_id: str
    country: None | str
    device: None | str
    browser: None | str
    source: None | str
    visit_number: int | None
    language: None | str
    total_ms: int | None
    active_ms: int | None
    pages: int
    ended_how: None | str
    journey: Any | None
    events: list[Any] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        visit_id = self.visit_id

        country: None | str
        country = self.country

        device: None | str
        device = self.device

        browser: None | str
        browser = self.browser

        source: None | str
        source = self.source

        visit_number: int | None
        visit_number = self.visit_number

        language: None | str
        language = self.language

        total_ms: int | None
        total_ms = self.total_ms

        active_ms: int | None
        active_ms = self.active_ms

        pages = self.pages

        ended_how: None | str
        ended_how = self.ended_how

        journey: Any | None
        journey = self.journey

        events: list[Any] | Unset = UNSET
        if not isinstance(self.events, Unset):
            events = self.events




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "visit_id": visit_id,
            "country": country,
            "device": device,
            "browser": browser,
            "source": source,
            "visit_number": visit_number,
            "language": language,
            "total_ms": total_ms,
            "active_ms": active_ms,
            "pages": pages,
            "ended_how": ended_how,
            "journey": journey,
        })
        if events is not UNSET:
            field_dict["events"] = events

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        visit_id = d.pop("visit_id")

        def _parse_country(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        country = _parse_country(d.pop("country"))


        def _parse_device(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        device = _parse_device(d.pop("device"))


        def _parse_browser(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        browser = _parse_browser(d.pop("browser"))


        def _parse_source(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        source = _parse_source(d.pop("source"))


        def _parse_visit_number(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        visit_number = _parse_visit_number(d.pop("visit_number"))


        def _parse_language(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        language = _parse_language(d.pop("language"))


        def _parse_total_ms(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        total_ms = _parse_total_ms(d.pop("total_ms"))


        def _parse_active_ms(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        active_ms = _parse_active_ms(d.pop("active_ms"))


        pages = d.pop("pages")

        def _parse_ended_how(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        ended_how = _parse_ended_how(d.pop("ended_how"))


        def _parse_journey(data: object) -> Any | None:
            if data is None:
                return data
            return cast(Any | None, data)

        journey = _parse_journey(d.pop("journey"))


        events = cast(list[Any], d.pop("events", UNSET))


        live_visit = cls(
            visit_id=visit_id,
            country=country,
            device=device,
            browser=browser,
            source=source,
            visit_number=visit_number,
            language=language,
            total_ms=total_ms,
            active_ms=active_ms,
            pages=pages,
            ended_how=ended_how,
            journey=journey,
            events=events,
        )


        live_visit.additional_properties = d
        return live_visit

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
