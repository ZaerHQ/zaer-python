from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="Features")



@_attrs_define
class Features:
    """ The parts of the API switched on here. A part that is off answers 404.

        Attributes:
            live (bool):
            pictures (bool):
            designs (bool):
            ask_visitor (bool):
            webhooks (bool):
            exports_pdf (bool):
     """

    live: bool
    pictures: bool
    designs: bool
    ask_visitor: bool
    webhooks: bool
    exports_pdf: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        live = self.live

        pictures = self.pictures

        designs = self.designs

        ask_visitor = self.ask_visitor

        webhooks = self.webhooks

        exports_pdf = self.exports_pdf


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "live": live,
            "pictures": pictures,
            "designs": designs,
            "ask_visitor": ask_visitor,
            "webhooks": webhooks,
            "exports_pdf": exports_pdf,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        live = d.pop("live")

        pictures = d.pop("pictures")

        designs = d.pop("designs")

        ask_visitor = d.pop("ask_visitor")

        webhooks = d.pop("webhooks")

        exports_pdf = d.pop("exports_pdf")

        features = cls(
            live=live,
            pictures=pictures,
            designs=designs,
            ask_visitor=ask_visitor,
            webhooks=webhooks,
            exports_pdf=exports_pdf,
        )


        features.additional_properties = d
        return features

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
