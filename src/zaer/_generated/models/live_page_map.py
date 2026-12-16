from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.picture import Picture





T = TypeVar("T", bound="LivePageMap")



@_attrs_define
class LivePageMap:
    """ 
        Attributes:
            path (str):
            device (None | str):
            picture (None | Picture):
            taken_at (datetime.datetime | None):
            clicks (list[Any]):
            dead_clicks (list[Any]):
            scroll (list[Any]):
            sections (list[Any]):
     """

    path: str
    device: None | str
    picture: None | Picture
    taken_at: datetime.datetime | None
    clicks: list[Any]
    dead_clicks: list[Any]
    scroll: list[Any]
    sections: list[Any]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.picture import Picture # noqa: PLC0415
        path = self.path

        device: None | str
        device = self.device

        picture: dict[str, Any] | None
        if isinstance(self.picture, Picture):
            picture = self.picture.to_dict()
        else:
            picture = self.picture

        taken_at: None | str
        if isinstance(self.taken_at, datetime.datetime):
            taken_at = self.taken_at.isoformat()
        else:
            taken_at = self.taken_at

        clicks = self.clicks



        dead_clicks = self.dead_clicks



        scroll = self.scroll



        sections = self.sections




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "path": path,
            "device": device,
            "picture": picture,
            "taken_at": taken_at,
            "clicks": clicks,
            "dead_clicks": dead_clicks,
            "scroll": scroll,
            "sections": sections,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.picture import Picture # noqa: PLC0415
        d = dict(src_dict)
        path = d.pop("path")

        def _parse_device(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        device = _parse_device(d.pop("device"))


        def _parse_picture(data: object) -> None | Picture:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                picture_type_0 = Picture.from_dict(data)



                return picture_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Picture, data)

        picture = _parse_picture(d.pop("picture"))


        def _parse_taken_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                taken_at_type_0 = datetime.datetime.fromisoformat(data)



                return taken_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        taken_at = _parse_taken_at(d.pop("taken_at"))


        clicks = cast(list[Any], d.pop("clicks"))


        dead_clicks = cast(list[Any], d.pop("dead_clicks"))


        scroll = cast(list[Any], d.pop("scroll"))


        sections = cast(list[Any], d.pop("sections"))


        live_page_map = cls(
            path=path,
            device=device,
            picture=picture,
            taken_at=taken_at,
            clicks=clicks,
            dead_clicks=dead_clicks,
            scroll=scroll,
            sections=sections,
        )


        live_page_map.additional_properties = d
        return live_page_map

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
