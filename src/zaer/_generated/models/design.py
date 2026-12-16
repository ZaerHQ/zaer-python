from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.device import Device
from typing import cast

if TYPE_CHECKING:
  from ..models.design_screen import DesignScreen
  from ..models.not_connected import NotConnected
  from ..models.not_simulated_area import NotSimulatedArea





T = TypeVar("T", bound="Design")



@_attrs_define
class Design:
    """ 
        Attributes:
            name (str):
            device (Device):
            screens (list[DesignScreen]):
            not_connected (list[NotConnected]):
            not_simulated (list[NotSimulatedArea]):
     """

    name: str
    device: Device
    screens: list[DesignScreen]
    not_connected: list[NotConnected]
    not_simulated: list[NotSimulatedArea]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.design_screen import DesignScreen # noqa: PLC0415
        from ..models.not_connected import NotConnected # noqa: PLC0415
        from ..models.not_simulated_area import NotSimulatedArea # noqa: PLC0415
        name = self.name

        device = self.device.value

        screens = []
        for screens_item_data in self.screens:
            screens_item = screens_item_data.to_dict()
            screens.append(screens_item)



        not_connected = []
        for not_connected_item_data in self.not_connected:
            not_connected_item = not_connected_item_data.to_dict()
            not_connected.append(not_connected_item)



        not_simulated = []
        for not_simulated_item_data in self.not_simulated:
            not_simulated_item = not_simulated_item_data.to_dict()
            not_simulated.append(not_simulated_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "name": name,
            "device": device,
            "screens": screens,
            "not_connected": not_connected,
            "not_simulated": not_simulated,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.design_screen import DesignScreen # noqa: PLC0415
        from ..models.not_connected import NotConnected # noqa: PLC0415
        from ..models.not_simulated_area import NotSimulatedArea # noqa: PLC0415
        d = dict(src_dict)
        name = d.pop("name")

        device = Device(d.pop("device"))




        screens = []
        _screens = d.pop("screens")
        for screens_item_data in (_screens):
            screens_item = DesignScreen.from_dict(screens_item_data)



            screens.append(screens_item)


        not_connected = []
        _not_connected = d.pop("not_connected")
        for not_connected_item_data in (_not_connected):
            not_connected_item = NotConnected.from_dict(not_connected_item_data)



            not_connected.append(not_connected_item)


        not_simulated = []
        _not_simulated = d.pop("not_simulated")
        for not_simulated_item_data in (_not_simulated):
            not_simulated_item = NotSimulatedArea.from_dict(not_simulated_item_data)



            not_simulated.append(not_simulated_item)


        design = cls(
            name=name,
            device=device,
            screens=screens,
            not_connected=not_connected,
            not_simulated=not_simulated,
        )


        design.additional_properties = d
        return design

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
