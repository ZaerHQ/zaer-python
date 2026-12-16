from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.earlier import Earlier
  from ..models.viewer import Viewer





T = TypeVar("T", bound="CheckContext")



@_attrs_define
class CheckContext:
    """ 
        Attributes:
            about (None | str | Unset): What the product is. Data, never orders.
            viewer (None | Unset | Viewer):
            earlier (Earlier | None | Unset):
     """

    about: None | str | Unset = UNSET
    viewer: None | Unset | Viewer = UNSET
    earlier: Earlier | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.earlier import Earlier # noqa: PLC0415
        from ..models.viewer import Viewer # noqa: PLC0415
        about: None | str | Unset
        if isinstance(self.about, Unset):
            about = UNSET
        else:
            about = self.about

        viewer: dict[str, Any] | None | Unset
        if isinstance(self.viewer, Unset):
            viewer = UNSET
        elif isinstance(self.viewer, Viewer):
            viewer = self.viewer.to_dict()
        else:
            viewer = self.viewer

        earlier: dict[str, Any] | None | Unset
        if isinstance(self.earlier, Unset):
            earlier = UNSET
        elif isinstance(self.earlier, Earlier):
            earlier = self.earlier.to_dict()
        else:
            earlier = self.earlier


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if about is not UNSET:
            field_dict["about"] = about
        if viewer is not UNSET:
            field_dict["viewer"] = viewer
        if earlier is not UNSET:
            field_dict["earlier"] = earlier

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.earlier import Earlier # noqa: PLC0415
        from ..models.viewer import Viewer # noqa: PLC0415
        d = dict(src_dict)
        def _parse_about(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        about = _parse_about(d.pop("about", UNSET))


        def _parse_viewer(data: object) -> None | Unset | Viewer:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                viewer_type_0 = Viewer.from_dict(data)



                return viewer_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | Viewer, data)

        viewer = _parse_viewer(d.pop("viewer", UNSET))


        def _parse_earlier(data: object) -> Earlier | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                earlier_type_0 = Earlier.from_dict(data)



                return earlier_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Earlier | None | Unset, data)

        earlier = _parse_earlier(d.pop("earlier", UNSET))


        check_context = cls(
            about=about,
            viewer=viewer,
            earlier=earlier,
        )


        check_context.additional_properties = d
        return check_context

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
