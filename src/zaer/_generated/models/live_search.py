from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="LiveSearch")



@_attrs_define
class LiveSearch:
    """ 
        Attributes:
            sources (list[Any]):
            ai_tools (Any | None):
            landing (list[Any]):
            keywords (list[Any]):
            rank_checks (list[Any] | None): Pro: null on a Free site.
     """

    sources: list[Any]
    ai_tools: Any | None
    landing: list[Any]
    keywords: list[Any]
    rank_checks: list[Any] | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        sources = self.sources



        ai_tools: Any | None
        ai_tools = self.ai_tools

        landing = self.landing



        keywords = self.keywords



        rank_checks: list[Any] | None
        if isinstance(self.rank_checks, list):
            rank_checks = self.rank_checks


        else:
            rank_checks = self.rank_checks


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "sources": sources,
            "ai_tools": ai_tools,
            "landing": landing,
            "keywords": keywords,
            "rank_checks": rank_checks,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        sources = cast(list[Any], d.pop("sources"))


        def _parse_ai_tools(data: object) -> Any | None:
            if data is None:
                return data
            return cast(Any | None, data)

        ai_tools = _parse_ai_tools(d.pop("ai_tools"))


        landing = cast(list[Any], d.pop("landing"))


        keywords = cast(list[Any], d.pop("keywords"))


        def _parse_rank_checks(data: object) -> list[Any] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                rank_checks_type_0 = cast(list[Any], data)

                return rank_checks_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Any] | None, data)

        rank_checks = _parse_rank_checks(d.pop("rank_checks"))


        live_search = cls(
            sources=sources,
            ai_tools=ai_tools,
            landing=landing,
            keywords=keywords,
            rank_checks=rank_checks,
        )


        live_search.additional_properties = d
        return live_search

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
