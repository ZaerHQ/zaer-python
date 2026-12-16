from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.export_format import ExportFormat
from ..models.export_part import ExportPart
from ..models.locale import Locale
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ExportIn")



@_attrs_define
class ExportIn:
    """ A CSV needs `part` (and `visitor_id` for `steps`); a PDF takes neither.

        Attributes:
            format_ (ExportFormat):
            part (ExportPart | None | Unset):
            visitor_id (None | str | Unset): `vis_...`, for the `steps` CSV.
            locale (Locale | None | Unset):
     """

    format_: ExportFormat
    part: ExportPart | None | Unset = UNSET
    visitor_id: None | str | Unset = UNSET
    locale: Locale | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        format_ = self.format_.value

        part: None | str | Unset
        if isinstance(self.part, Unset):
            part = UNSET
        elif isinstance(self.part, ExportPart):
            part = self.part.value
        else:
            part = self.part

        visitor_id: None | str | Unset
        if isinstance(self.visitor_id, Unset):
            visitor_id = UNSET
        else:
            visitor_id = self.visitor_id

        locale: None | str | Unset
        if isinstance(self.locale, Unset):
            locale = UNSET
        elif isinstance(self.locale, Locale):
            locale = self.locale.value
        else:
            locale = self.locale


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "format": format_,
        })
        if part is not UNSET:
            field_dict["part"] = part
        if visitor_id is not UNSET:
            field_dict["visitor_id"] = visitor_id
        if locale is not UNSET:
            field_dict["locale"] = locale

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        format_ = ExportFormat(d.pop("format"))




        def _parse_part(data: object) -> ExportPart | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                part_type_0 = ExportPart(data)



                return part_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ExportPart | None | Unset, data)

        part = _parse_part(d.pop("part", UNSET))


        def _parse_visitor_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        visitor_id = _parse_visitor_id(d.pop("visitor_id", UNSET))


        def _parse_locale(data: object) -> Locale | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                locale_type_0 = Locale(data)



                return locale_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Locale | None | Unset, data)

        locale = _parse_locale(d.pop("locale", UNSET))


        export_in = cls(
            format_=format_,
            part=part,
            visitor_id=visitor_id,
            locale=locale,
        )


        export_in.additional_properties = d
        return export_in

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
