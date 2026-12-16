from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="IssueQuote")



@_attrs_define
class IssueQuote:
    """ 
        Attributes:
            visitor_id (str):
            name (str):
            step (int | None):
            text (str): (site)
            original (None | str):
            language (None | str):
     """

    visitor_id: str
    name: str
    step: int | None
    text: str
    original: None | str
    language: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        visitor_id = self.visitor_id

        name = self.name

        step: int | None
        step = self.step

        text = self.text

        original: None | str
        original = self.original

        language: None | str
        language = self.language


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "visitor_id": visitor_id,
            "name": name,
            "step": step,
            "text": text,
            "original": original,
            "language": language,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        visitor_id = d.pop("visitor_id")

        name = d.pop("name")

        def _parse_step(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        step = _parse_step(d.pop("step"))


        text = d.pop("text")

        def _parse_original(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        original = _parse_original(d.pop("original"))


        def _parse_language(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        language = _parse_language(d.pop("language"))


        issue_quote = cls(
            visitor_id=visitor_id,
            name=name,
            step=step,
            text=text,
            original=original,
            language=language,
        )


        issue_quote.additional_properties = d
        return issue_quote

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
