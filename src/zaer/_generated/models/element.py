from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.element_kind import ElementKind
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.rect import Rect





T = TypeVar("T", bound="Element")



@_attrs_define
class Element:
    """ What a design tool knows about one layer of the screen. Left out, Zaer reads the picture.

        Attributes:
            box (Rect): In the screen's pixels.
            kind (ElementKind):
            name (None | str | Unset):
            font_px (float | None | Unset):
            font_weight (int | None | Unset):
            text_color (None | str | Unset):
            background_color (None | str | Unset):
            tappable (bool | None | Unset):
     """

    box: Rect
    kind: ElementKind
    name: None | str | Unset = UNSET
    font_px: float | None | Unset = UNSET
    font_weight: int | None | Unset = UNSET
    text_color: None | str | Unset = UNSET
    background_color: None | str | Unset = UNSET
    tappable: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.rect import Rect # noqa: PLC0415
        box = self.box.to_dict()

        kind = self.kind.value

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        font_px: float | None | Unset
        if isinstance(self.font_px, Unset):
            font_px = UNSET
        else:
            font_px = self.font_px

        font_weight: int | None | Unset
        if isinstance(self.font_weight, Unset):
            font_weight = UNSET
        else:
            font_weight = self.font_weight

        text_color: None | str | Unset
        if isinstance(self.text_color, Unset):
            text_color = UNSET
        else:
            text_color = self.text_color

        background_color: None | str | Unset
        if isinstance(self.background_color, Unset):
            background_color = UNSET
        else:
            background_color = self.background_color

        tappable: bool | None | Unset
        if isinstance(self.tappable, Unset):
            tappable = UNSET
        else:
            tappable = self.tappable


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "box": box,
            "kind": kind,
        })
        if name is not UNSET:
            field_dict["name"] = name
        if font_px is not UNSET:
            field_dict["font_px"] = font_px
        if font_weight is not UNSET:
            field_dict["font_weight"] = font_weight
        if text_color is not UNSET:
            field_dict["text_color"] = text_color
        if background_color is not UNSET:
            field_dict["background_color"] = background_color
        if tappable is not UNSET:
            field_dict["tappable"] = tappable

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.rect import Rect # noqa: PLC0415
        d = dict(src_dict)
        box = Rect.from_dict(d.pop("box"))




        kind = ElementKind(d.pop("kind"))




        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_font_px(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        font_px = _parse_font_px(d.pop("font_px", UNSET))


        def _parse_font_weight(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        font_weight = _parse_font_weight(d.pop("font_weight", UNSET))


        def _parse_text_color(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        text_color = _parse_text_color(d.pop("text_color", UNSET))


        def _parse_background_color(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        background_color = _parse_background_color(d.pop("background_color", UNSET))


        def _parse_tappable(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        tappable = _parse_tappable(d.pop("tappable", UNSET))


        element = cls(
            box=box,
            kind=kind,
            name=name,
            font_px=font_px,
            font_weight=font_weight,
            text_color=text_color,
            background_color=background_color,
            tappable=tappable,
        )


        element.additional_properties = d
        return element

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
