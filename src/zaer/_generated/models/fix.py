from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="Fix")



@_attrs_define
class Fix:
    """ Code to try: checked before it leaves (no addresses, tags, commands or `url(`). Review it before applying.

        Attributes:
            selector (None | str):
            fragile (bool):
            css (None | str):
            old_text (None | str):
            new_text (None | str):
            review_before_applying (bool):
     """

    selector: None | str
    fragile: bool
    css: None | str
    old_text: None | str
    new_text: None | str
    review_before_applying: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        selector: None | str
        selector = self.selector

        fragile = self.fragile

        css: None | str
        css = self.css

        old_text: None | str
        old_text = self.old_text

        new_text: None | str
        new_text = self.new_text

        review_before_applying = self.review_before_applying


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "selector": selector,
            "fragile": fragile,
            "css": css,
            "old_text": old_text,
            "new_text": new_text,
            "review_before_applying": review_before_applying,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_selector(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        selector = _parse_selector(d.pop("selector"))


        fragile = d.pop("fragile")

        def _parse_css(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        css = _parse_css(d.pop("css"))


        def _parse_old_text(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        old_text = _parse_old_text(d.pop("old_text"))


        def _parse_new_text(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        new_text = _parse_new_text(d.pop("new_text"))


        review_before_applying = d.pop("review_before_applying")

        fix = cls(
            selector=selector,
            fragile=fragile,
            css=css,
            old_text=old_text,
            new_text=new_text,
            review_before_applying=review_before_applying,
        )


        fix.additional_properties = d
        return fix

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
