from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.live_install import LiveInstall
  from ..models.live_site import LiveSite





T = TypeVar("T", bound="LiveSiteMade")



@_attrs_define
class LiveSiteMade:
    """ 
        Attributes:
            site (LiveSite):
            install (LiveInstall):
     """

    site: LiveSite
    install: LiveInstall
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.live_install import LiveInstall # noqa: PLC0415
        from ..models.live_site import LiveSite # noqa: PLC0415
        site = self.site.to_dict()

        install = self.install.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "site": site,
            "install": install,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.live_install import LiveInstall # noqa: PLC0415
        from ..models.live_site import LiveSite # noqa: PLC0415
        d = dict(src_dict)
        site = LiveSite.from_dict(d.pop("site"))




        install = LiveInstall.from_dict(d.pop("install"))




        live_site_made = cls(
            site=site,
            install=install,
        )


        live_site_made.additional_properties = d
        return live_site_made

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
