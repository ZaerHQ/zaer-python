from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.win_kind import WinKind
from typing import cast

if TYPE_CHECKING:
  from ..models.win_number import WinNumber
  from ..models.win_quote import WinQuote
  from ..models.win_saw import WinSaw





T = TypeVar("T", bound="Win")



@_attrs_define
class Win:
    """ 
        Attributes:
            kind (WinKind):
            title (str):
            line (str):
            who (str):
            where (str):
            page_name (str):
            quote (None | WinQuote):
            keep (str):
            numbers (list[WinNumber]):
            issue_id (None | str):
            saw (None | WinSaw):
     """

    kind: WinKind
    title: str
    line: str
    who: str
    where: str
    page_name: str
    quote: None | WinQuote
    keep: str
    numbers: list[WinNumber]
    issue_id: None | str
    saw: None | WinSaw
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.win_number import WinNumber # noqa: PLC0415
        from ..models.win_quote import WinQuote # noqa: PLC0415
        from ..models.win_saw import WinSaw # noqa: PLC0415
        kind = self.kind.value

        title = self.title

        line = self.line

        who = self.who

        where = self.where

        page_name = self.page_name

        quote: dict[str, Any] | None
        if isinstance(self.quote, WinQuote):
            quote = self.quote.to_dict()
        else:
            quote = self.quote

        keep = self.keep

        numbers = []
        for numbers_item_data in self.numbers:
            numbers_item = numbers_item_data.to_dict()
            numbers.append(numbers_item)



        issue_id: None | str
        issue_id = self.issue_id

        saw: dict[str, Any] | None
        if isinstance(self.saw, WinSaw):
            saw = self.saw.to_dict()
        else:
            saw = self.saw


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "kind": kind,
            "title": title,
            "line": line,
            "who": who,
            "where": where,
            "page_name": page_name,
            "quote": quote,
            "keep": keep,
            "numbers": numbers,
            "issue_id": issue_id,
            "saw": saw,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.win_number import WinNumber # noqa: PLC0415
        from ..models.win_quote import WinQuote # noqa: PLC0415
        from ..models.win_saw import WinSaw # noqa: PLC0415
        d = dict(src_dict)
        kind = WinKind(d.pop("kind"))




        title = d.pop("title")

        line = d.pop("line")

        who = d.pop("who")

        where = d.pop("where")

        page_name = d.pop("page_name")

        def _parse_quote(data: object) -> None | WinQuote:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                quote_type_0 = WinQuote.from_dict(data)



                return quote_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | WinQuote, data)

        quote = _parse_quote(d.pop("quote"))


        keep = d.pop("keep")

        numbers = []
        _numbers = d.pop("numbers")
        for numbers_item_data in (_numbers):
            numbers_item = WinNumber.from_dict(numbers_item_data)



            numbers.append(numbers_item)


        def _parse_issue_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        issue_id = _parse_issue_id(d.pop("issue_id"))


        def _parse_saw(data: object) -> None | WinSaw:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                saw_type_0 = WinSaw.from_dict(data)



                return saw_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | WinSaw, data)

        saw = _parse_saw(d.pop("saw"))


        win = cls(
            kind=kind,
            title=title,
            line=line,
            who=who,
            where=where,
            page_name=page_name,
            quote=quote,
            keep=keep,
            numbers=numbers,
            issue_id=issue_id,
            saw=saw,
        )


        win.additional_properties = d
        return win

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
