from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.page_type import PageType
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.look import Look
  from ..models.map_result import MapResult
  from ..models.picture import Picture
  from ..models.what_happened import WhatHappened





T = TypeVar("T", bound="Page")



@_attrs_define
class Page:
    """ `note`: "Maps are a model's estimate of where eyes go, not a recording of a real person."

        Attributes:
            id (str): `pag_...`
            url (str):
            address (str): (site)
            name (str): (site)
            title (None | str): (site)
            heading (None | str): (site)
            type_ (None | PageType):
            error_page (bool):
            visitors (int):
            visitor_ids (list[str]):
            screen (None | Picture):
            what_happened (list[WhatHappened]):
            issue_ids (list[str]):
            note (str):
            first_looks (list[Look] | Unset): One page only.
            maps (list[MapResult] | Unset): One page only.
     """

    id: str
    url: str
    address: str
    name: str
    title: None | str
    heading: None | str
    type_: None | PageType
    error_page: bool
    visitors: int
    visitor_ids: list[str]
    screen: None | Picture
    what_happened: list[WhatHappened]
    issue_ids: list[str]
    note: str
    first_looks: list[Look] | Unset = UNSET
    maps: list[MapResult] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.look import Look # noqa: PLC0415
        from ..models.map_result import MapResult # noqa: PLC0415
        from ..models.picture import Picture # noqa: PLC0415
        from ..models.what_happened import WhatHappened # noqa: PLC0415
        id = self.id

        url = self.url

        address = self.address

        name = self.name

        title: None | str
        title = self.title

        heading: None | str
        heading = self.heading

        type_: None | str
        if isinstance(self.type_, PageType):
            type_ = self.type_.value
        else:
            type_ = self.type_

        error_page = self.error_page

        visitors = self.visitors

        visitor_ids = self.visitor_ids



        screen: dict[str, Any] | None
        if isinstance(self.screen, Picture):
            screen = self.screen.to_dict()
        else:
            screen = self.screen

        what_happened = []
        for what_happened_item_data in self.what_happened:
            what_happened_item = what_happened_item_data.to_dict()
            what_happened.append(what_happened_item)



        issue_ids = self.issue_ids



        note = self.note

        first_looks: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.first_looks, Unset):
            first_looks = []
            for first_looks_item_data in self.first_looks:
                first_looks_item = first_looks_item_data.to_dict()
                first_looks.append(first_looks_item)



        maps: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.maps, Unset):
            maps = []
            for maps_item_data in self.maps:
                maps_item = maps_item_data.to_dict()
                maps.append(maps_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "url": url,
            "address": address,
            "name": name,
            "title": title,
            "heading": heading,
            "type": type_,
            "error_page": error_page,
            "visitors": visitors,
            "visitor_ids": visitor_ids,
            "screen": screen,
            "what_happened": what_happened,
            "issue_ids": issue_ids,
            "note": note,
        })
        if first_looks is not UNSET:
            field_dict["first_looks"] = first_looks
        if maps is not UNSET:
            field_dict["maps"] = maps

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.look import Look # noqa: PLC0415
        from ..models.map_result import MapResult # noqa: PLC0415
        from ..models.picture import Picture # noqa: PLC0415
        from ..models.what_happened import WhatHappened # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id")

        url = d.pop("url")

        address = d.pop("address")

        name = d.pop("name")

        def _parse_title(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        title = _parse_title(d.pop("title"))


        def _parse_heading(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        heading = _parse_heading(d.pop("heading"))


        def _parse_type_(data: object) -> None | PageType:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                type_type_0 = PageType(data)



                return type_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PageType, data)

        type_ = _parse_type_(d.pop("type"))


        error_page = d.pop("error_page")

        visitors = d.pop("visitors")

        visitor_ids = cast(list[str], d.pop("visitor_ids"))


        def _parse_screen(data: object) -> None | Picture:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                screen_type_0 = Picture.from_dict(data)



                return screen_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Picture, data)

        screen = _parse_screen(d.pop("screen"))


        what_happened = []
        _what_happened = d.pop("what_happened")
        for what_happened_item_data in (_what_happened):
            what_happened_item = WhatHappened.from_dict(what_happened_item_data)



            what_happened.append(what_happened_item)


        issue_ids = cast(list[str], d.pop("issue_ids"))


        note = d.pop("note")

        _first_looks = d.pop("first_looks", UNSET)
        first_looks: list[Look] | Unset = UNSET
        if _first_looks is not UNSET:
            first_looks = []
            for first_looks_item_data in _first_looks:
                first_looks_item = Look.from_dict(first_looks_item_data)



                first_looks.append(first_looks_item)


        _maps = d.pop("maps", UNSET)
        maps: list[MapResult] | Unset = UNSET
        if _maps is not UNSET:
            maps = []
            for maps_item_data in _maps:
                maps_item = MapResult.from_dict(maps_item_data)



                maps.append(maps_item)


        page = cls(
            id=id,
            url=url,
            address=address,
            name=name,
            title=title,
            heading=heading,
            type_=type_,
            error_page=error_page,
            visitors=visitors,
            visitor_ids=visitor_ids,
            screen=screen,
            what_happened=what_happened,
            issue_ids=issue_ids,
            note=note,
            first_looks=first_looks,
            maps=maps,
        )


        page.additional_properties = d
        return page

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
