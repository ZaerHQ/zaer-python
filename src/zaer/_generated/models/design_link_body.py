from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.link_action import LinkAction
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.rect import Rect





T = TypeVar("T", bound="DesignLinkBody")



@_attrs_define
class DesignLinkBody:
    """ 
        Attributes:
            from_ (str): The screen the area is on.
            area (Rect): In the screen's pixels.
            to (None | str | Unset):
            action (LinkAction | Unset):
            to_y (float | None | Unset): `scroll_to`: where on the screen.
            after_ms (int | None | Unset): Goes by itself after this long on the screen.
     """

    from_: str
    area: Rect
    to: None | str | Unset = UNSET
    action: LinkAction | Unset = UNSET
    to_y: float | None | Unset = UNSET
    after_ms: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.rect import Rect # noqa: PLC0415
        from_ = self.from_

        area = self.area.to_dict()

        to: None | str | Unset
        if isinstance(self.to, Unset):
            to = UNSET
        else:
            to = self.to

        action: str | Unset = UNSET
        if not isinstance(self.action, Unset):
            action = self.action.value


        to_y: float | None | Unset
        if isinstance(self.to_y, Unset):
            to_y = UNSET
        else:
            to_y = self.to_y

        after_ms: int | None | Unset
        if isinstance(self.after_ms, Unset):
            after_ms = UNSET
        else:
            after_ms = self.after_ms


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "from": from_,
            "area": area,
        })
        if to is not UNSET:
            field_dict["to"] = to
        if action is not UNSET:
            field_dict["action"] = action
        if to_y is not UNSET:
            field_dict["to_y"] = to_y
        if after_ms is not UNSET:
            field_dict["after_ms"] = after_ms

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.rect import Rect # noqa: PLC0415
        d = dict(src_dict)
        from_ = d.pop("from")

        area = Rect.from_dict(d.pop("area"))




        def _parse_to(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        to = _parse_to(d.pop("to", UNSET))


        _action = d.pop("action", UNSET)
        action: LinkAction | Unset
        if isinstance(_action,  Unset):
            action = UNSET
        else:
            action = LinkAction(_action)




        def _parse_to_y(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        to_y = _parse_to_y(d.pop("to_y", UNSET))


        def _parse_after_ms(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        after_ms = _parse_after_ms(d.pop("after_ms", UNSET))


        design_link_body = cls(
            from_=from_,
            area=area,
            to=to,
            action=action,
            to_y=to_y,
            after_ms=after_ms,
        )


        design_link_body.additional_properties = d
        return design_link_body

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
