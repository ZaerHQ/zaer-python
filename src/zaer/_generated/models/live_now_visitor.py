from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime






T = TypeVar("T", bound="LiveNowVisitor")



@_attrs_define
class LiveNowVisitor:
    """ One visitor on the site now, by a short label that names nobody across visits.

        Attributes:
            label (str):
            country (None | str):
            device (None | str):
            language (None | str):
            page_type (None | str):
            path (None | str):
            state (None | str):
            journey (Any | None):
            is_returning (bool | None):
            started_at (datetime.datetime | None):
            last_seen_at (datetime.datetime | None):
     """

    label: str
    country: None | str
    device: None | str
    language: None | str
    page_type: None | str
    path: None | str
    state: None | str
    journey: Any | None
    is_returning: bool | None
    started_at: datetime.datetime | None
    last_seen_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        label = self.label

        country: None | str
        country = self.country

        device: None | str
        device = self.device

        language: None | str
        language = self.language

        page_type: None | str
        page_type = self.page_type

        path: None | str
        path = self.path

        state: None | str
        state = self.state

        journey: Any | None
        journey = self.journey

        is_returning: bool | None
        is_returning = self.is_returning

        started_at: None | str
        if isinstance(self.started_at, datetime.datetime):
            started_at = self.started_at.isoformat()
        else:
            started_at = self.started_at

        last_seen_at: None | str
        if isinstance(self.last_seen_at, datetime.datetime):
            last_seen_at = self.last_seen_at.isoformat()
        else:
            last_seen_at = self.last_seen_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "label": label,
            "country": country,
            "device": device,
            "language": language,
            "page_type": page_type,
            "path": path,
            "state": state,
            "journey": journey,
            "is_returning": is_returning,
            "started_at": started_at,
            "last_seen_at": last_seen_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        label = d.pop("label")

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


        def _parse_language(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        language = _parse_language(d.pop("language"))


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


        def _parse_state(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        state = _parse_state(d.pop("state"))


        def _parse_journey(data: object) -> Any | None:
            if data is None:
                return data
            return cast(Any | None, data)

        journey = _parse_journey(d.pop("journey"))


        def _parse_is_returning(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        is_returning = _parse_is_returning(d.pop("is_returning"))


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


        live_now_visitor = cls(
            label=label,
            country=country,
            device=device,
            language=language,
            page_type=page_type,
            path=path,
            state=state,
            journey=journey,
            is_returning=is_returning,
            started_at=started_at,
            last_seen_at=last_seen_at,
        )


        live_now_visitor.additional_properties = d
        return live_now_visitor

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
