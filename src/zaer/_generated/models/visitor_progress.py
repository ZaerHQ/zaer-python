from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.device import Device
from ..models.visitor_state import VisitorState
from typing import cast

if TYPE_CHECKING:
  from ..models.picture import Picture





T = TypeVar("T", bound="VisitorProgress")



@_attrs_define
class VisitorProgress:
    """ 
        Attributes:
            id (None | str): `vis_...` once the visit started.
            name (str):
            device (Device | None):
            state (VisitorState):
            steps (int):
            page (None | str): (site)
            thought (None | str): (site)
            patience_left (float | None):
            trust (float | None):
            elapsed_s (float | None):
            screen (None | Picture):
     """

    id: None | str
    name: str
    device: Device | None
    state: VisitorState
    steps: int
    page: None | str
    thought: None | str
    patience_left: float | None
    trust: float | None
    elapsed_s: float | None
    screen: None | Picture
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.picture import Picture # noqa: PLC0415
        id: None | str
        id = self.id

        name = self.name

        device: None | str
        if isinstance(self.device, Device):
            device = self.device.value
        else:
            device = self.device

        state = self.state.value

        steps = self.steps

        page: None | str
        page = self.page

        thought: None | str
        thought = self.thought

        patience_left: float | None
        patience_left = self.patience_left

        trust: float | None
        trust = self.trust

        elapsed_s: float | None
        elapsed_s = self.elapsed_s

        screen: dict[str, Any] | None
        if isinstance(self.screen, Picture):
            screen = self.screen.to_dict()
        else:
            screen = self.screen


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "name": name,
            "device": device,
            "state": state,
            "steps": steps,
            "page": page,
            "thought": thought,
            "patience_left": patience_left,
            "trust": trust,
            "elapsed_s": elapsed_s,
            "screen": screen,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.picture import Picture # noqa: PLC0415
        d = dict(src_dict)
        def _parse_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        id = _parse_id(d.pop("id"))


        name = d.pop("name")

        def _parse_device(data: object) -> Device | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                device_type_0 = Device(data)



                return device_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Device | None, data)

        device = _parse_device(d.pop("device"))


        state = VisitorState(d.pop("state"))




        steps = d.pop("steps")

        def _parse_page(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        page = _parse_page(d.pop("page"))


        def _parse_thought(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        thought = _parse_thought(d.pop("thought"))


        def _parse_patience_left(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        patience_left = _parse_patience_left(d.pop("patience_left"))


        def _parse_trust(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        trust = _parse_trust(d.pop("trust"))


        def _parse_elapsed_s(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        elapsed_s = _parse_elapsed_s(d.pop("elapsed_s"))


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


        visitor_progress = cls(
            id=id,
            name=name,
            device=device,
            state=state,
            steps=steps,
            page=page,
            thought=thought,
            patience_left=patience_left,
            trust=trust,
            elapsed_s=elapsed_s,
            screen=screen,
        )


        visitor_progress.additional_properties = d
        return visitor_progress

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
