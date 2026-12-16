from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.map_ import Map
from ..models.map_scale import MapScale
from typing import cast

if TYPE_CHECKING:
  from ..models.picture import Picture





T = TypeVar("T", bound="MapResult")



@_attrs_define
class MapResult:
    """ 
        Attributes:
            map_ (Map):
            scale (MapScale):
            average (float):
            peak (float):
            share_above_half (float):
            overlay (None | Picture): The map laid over the screen. Null when it can't be drawn.
            raw (None | Picture):
     """

    map_: Map
    scale: MapScale
    average: float
    peak: float
    share_above_half: float
    overlay: None | Picture
    raw: None | Picture
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.picture import Picture # noqa: PLC0415
        map_ = self.map_.value

        scale = self.scale.value

        average = self.average

        peak = self.peak

        share_above_half = self.share_above_half

        overlay: dict[str, Any] | None
        if isinstance(self.overlay, Picture):
            overlay = self.overlay.to_dict()
        else:
            overlay = self.overlay

        raw: dict[str, Any] | None
        if isinstance(self.raw, Picture):
            raw = self.raw.to_dict()
        else:
            raw = self.raw


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "map": map_,
            "scale": scale,
            "average": average,
            "peak": peak,
            "share_above_half": share_above_half,
            "overlay": overlay,
            "raw": raw,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.picture import Picture # noqa: PLC0415
        d = dict(src_dict)
        map_ = Map(d.pop("map"))




        scale = MapScale(d.pop("scale"))




        average = d.pop("average")

        peak = d.pop("peak")

        share_above_half = d.pop("share_above_half")

        def _parse_overlay(data: object) -> None | Picture:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                overlay_type_0 = Picture.from_dict(data)



                return overlay_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Picture, data)

        overlay = _parse_overlay(d.pop("overlay"))


        def _parse_raw(data: object) -> None | Picture:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                raw_type_0 = Picture.from_dict(data)



                return raw_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Picture, data)

        raw = _parse_raw(d.pop("raw"))


        map_result = cls(
            map_=map_,
            scale=scale,
            average=average,
            peak=peak,
            share_above_half=share_above_half,
            overlay=overlay,
            raw=raw,
        )


        map_result.additional_properties = d
        return map_result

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
