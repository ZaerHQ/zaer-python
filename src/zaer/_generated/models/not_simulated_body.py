from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.not_simulated_kind import NotSimulatedKind
from typing import cast

if TYPE_CHECKING:
  from ..models.rect import Rect





T = TypeVar("T", bound="NotSimulatedBody")



@_attrs_define
class NotSimulatedBody:
    """ 
        Attributes:
            screen (str):
            area (Rect): In the screen's pixels.
            kind (NotSimulatedKind):
     """

    screen: str
    area: Rect
    kind: NotSimulatedKind
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.rect import Rect # noqa: PLC0415
        screen = self.screen

        area = self.area.to_dict()

        kind = self.kind.value


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "screen": screen,
            "area": area,
            "kind": kind,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.rect import Rect # noqa: PLC0415
        d = dict(src_dict)
        screen = d.pop("screen")

        area = Rect.from_dict(d.pop("area"))




        kind = NotSimulatedKind(d.pop("kind"))




        not_simulated_body = cls(
            screen=screen,
            area=area,
            kind=kind,
        )


        not_simulated_body.additional_properties = d
        return not_simulated_body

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
