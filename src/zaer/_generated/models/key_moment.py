from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.moment_kind import MomentKind
from typing import cast

if TYPE_CHECKING:
  from ..models.picture import Picture
  from ..models.rect import Rect





T = TypeVar("T", bound="KeyMoment")



@_attrs_define
class KeyMoment:
    """ 
        Attributes:
            step (int):
            kind (MomentKind):
            issue_id (None | str):
            text (str):
            screen (None | Picture):
            box (None | Rect):
     """

    step: int
    kind: MomentKind
    issue_id: None | str
    text: str
    screen: None | Picture
    box: None | Rect
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.picture import Picture # noqa: PLC0415
        from ..models.rect import Rect # noqa: PLC0415
        step = self.step

        kind = self.kind.value

        issue_id: None | str
        issue_id = self.issue_id

        text = self.text

        screen: dict[str, Any] | None
        if isinstance(self.screen, Picture):
            screen = self.screen.to_dict()
        else:
            screen = self.screen

        box: dict[str, Any] | None
        if isinstance(self.box, Rect):
            box = self.box.to_dict()
        else:
            box = self.box


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "step": step,
            "kind": kind,
            "issue_id": issue_id,
            "text": text,
            "screen": screen,
            "box": box,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.picture import Picture # noqa: PLC0415
        from ..models.rect import Rect # noqa: PLC0415
        d = dict(src_dict)
        step = d.pop("step")

        kind = MomentKind(d.pop("kind"))




        def _parse_issue_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        issue_id = _parse_issue_id(d.pop("issue_id"))


        text = d.pop("text")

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


        key_moment = cls(
            step=step,
            kind=kind,
            issue_id=issue_id,
            text=text,
            screen=screen,
            box=box,
        )


        key_moment.additional_properties = d
        return key_moment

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
