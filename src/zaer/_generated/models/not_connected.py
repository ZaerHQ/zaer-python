from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.rect import Rect





T = TypeVar("T", bound="NotConnected")



@_attrs_define
class NotConnected:
    """ Something a visitor pressed that leads nowhere in the design.

        Attributes:
            screen_id (str):
            screen_name (str):
            element (str):
            box (None | Rect):
            visitors (int):
     """

    screen_id: str
    screen_name: str
    element: str
    box: None | Rect
    visitors: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.rect import Rect # noqa: PLC0415
        screen_id = self.screen_id

        screen_name = self.screen_name

        element = self.element

        box: dict[str, Any] | None
        if isinstance(self.box, Rect):
            box = self.box.to_dict()
        else:
            box = self.box

        visitors = self.visitors


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "screen_id": screen_id,
            "screen_name": screen_name,
            "element": element,
            "box": box,
            "visitors": visitors,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.rect import Rect # noqa: PLC0415
        d = dict(src_dict)
        screen_id = d.pop("screen_id")

        screen_name = d.pop("screen_name")

        element = d.pop("element")

        def _parse_box(data: object) -> None | Rect:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                box_type_0 = Rect.from_dict(data)



                return box_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Rect, data)

        box = _parse_box(d.pop("box"))


        visitors = d.pop("visitors")

        not_connected = cls(
            screen_id=screen_id,
            screen_name=screen_name,
            element=element,
            box=box,
            visitors=visitors,
        )


        not_connected.additional_properties = d
        return not_connected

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
