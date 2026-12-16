from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.export_format import ExportFormat
from ..models.export_part import ExportPart
from ..models.export_state import ExportState
from ..models.locale import Locale
from typing import cast
import datetime






T = TypeVar("T", bound="Export")



@_attrs_define
class Export:
    """ A CSV is `ready` in the answer; a PDF is `pending` until it is made. `url` is fresh for an hour.

        Attributes:
            id (str): `exp_...`
            state (ExportState): `pending` while it is being made, then `ready` or `failed`.
            format_ (ExportFormat):
            part (ExportPart | None):
            visitor_id (None | str):
            locale (Locale):
            url (None | str):
            expires_at (datetime.datetime | None):
            created_at (datetime.datetime):
     """

    id: str
    state: ExportState
    format_: ExportFormat
    part: ExportPart | None
    visitor_id: None | str
    locale: Locale
    url: None | str
    expires_at: datetime.datetime | None
    created_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        state = self.state.value

        format_ = self.format_.value

        part: None | str
        if isinstance(self.part, ExportPart):
            part = self.part.value
        else:
            part = self.part

        visitor_id: None | str
        visitor_id = self.visitor_id

        locale = self.locale.value

        url: None | str
        url = self.url

        expires_at: None | str
        if isinstance(self.expires_at, datetime.datetime):
            expires_at = self.expires_at.isoformat()
        else:
            expires_at = self.expires_at

        created_at = self.created_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "state": state,
            "format": format_,
            "part": part,
            "visitor_id": visitor_id,
            "locale": locale,
            "url": url,
            "expires_at": expires_at,
            "created_at": created_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        state = ExportState(d.pop("state"))




        format_ = ExportFormat(d.pop("format"))




        def _parse_part(data: object) -> ExportPart | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                part_type_0 = ExportPart(data)



                return part_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ExportPart | None, data)

        part = _parse_part(d.pop("part"))


        def _parse_visitor_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        visitor_id = _parse_visitor_id(d.pop("visitor_id"))


        locale = Locale(d.pop("locale"))




        def _parse_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        url = _parse_url(d.pop("url"))


        def _parse_expires_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expires_at_type_0 = datetime.datetime.fromisoformat(data)



                return expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        expires_at = _parse_expires_at(d.pop("expires_at"))


        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))




        export = cls(
            id=id,
            state=state,
            format_=format_,
            part=part,
            visitor_id=visitor_id,
            locale=locale,
            url=url,
            expires_at=expires_at,
            created_at=created_at,
        )


        export.additional_properties = d
        return export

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
