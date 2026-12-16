from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="LivePage")



@_attrs_define
class LivePage:
    """ A private page shows as `{path, page_type, private: true, text: "Blocked for confidentiality"}`.

        Attributes:
            path (None | str):
            page_type (None | str | Unset):
            visits (int | None | Unset):
            active_ms (float | None | Unset):
            speed (Any | None | Unset):
            pull (Any | None | Unset):
            private (bool | None | Unset):
            text (None | str | Unset):
     """

    path: None | str
    page_type: None | str | Unset = UNSET
    visits: int | None | Unset = UNSET
    active_ms: float | None | Unset = UNSET
    speed: Any | None | Unset = UNSET
    pull: Any | None | Unset = UNSET
    private: bool | None | Unset = UNSET
    text: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        path: None | str
        path = self.path

        page_type: None | str | Unset
        if isinstance(self.page_type, Unset):
            page_type = UNSET
        else:
            page_type = self.page_type

        visits: int | None | Unset
        if isinstance(self.visits, Unset):
            visits = UNSET
        else:
            visits = self.visits

        active_ms: float | None | Unset
        if isinstance(self.active_ms, Unset):
            active_ms = UNSET
        else:
            active_ms = self.active_ms

        speed: Any | None | Unset
        if isinstance(self.speed, Unset):
            speed = UNSET
        else:
            speed = self.speed

        pull: Any | None | Unset
        if isinstance(self.pull, Unset):
            pull = UNSET
        else:
            pull = self.pull

        private: bool | None | Unset
        if isinstance(self.private, Unset):
            private = UNSET
        else:
            private = self.private

        text: None | str | Unset
        if isinstance(self.text, Unset):
            text = UNSET
        else:
            text = self.text


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "path": path,
        })
        if page_type is not UNSET:
            field_dict["page_type"] = page_type
        if visits is not UNSET:
            field_dict["visits"] = visits
        if active_ms is not UNSET:
            field_dict["active_ms"] = active_ms
        if speed is not UNSET:
            field_dict["speed"] = speed
        if pull is not UNSET:
            field_dict["pull"] = pull
        if private is not UNSET:
            field_dict["private"] = private
        if text is not UNSET:
            field_dict["text"] = text

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_path(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        path = _parse_path(d.pop("path"))


        def _parse_page_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        page_type = _parse_page_type(d.pop("page_type", UNSET))


        def _parse_visits(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        visits = _parse_visits(d.pop("visits", UNSET))


        def _parse_active_ms(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        active_ms = _parse_active_ms(d.pop("active_ms", UNSET))


        def _parse_speed(data: object) -> Any | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Any | None | Unset, data)

        speed = _parse_speed(d.pop("speed", UNSET))


        def _parse_pull(data: object) -> Any | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Any | None | Unset, data)

        pull = _parse_pull(d.pop("pull", UNSET))


        def _parse_private(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        private = _parse_private(d.pop("private", UNSET))


        def _parse_text(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        text = _parse_text(d.pop("text", UNSET))


        live_page = cls(
            path=path,
            page_type=page_type,
            visits=visits,
            active_ms=active_ms,
            speed=speed,
            pull=pull,
            private=private,
            text=text,
        )


        live_page.additional_properties = d
        return live_page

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
