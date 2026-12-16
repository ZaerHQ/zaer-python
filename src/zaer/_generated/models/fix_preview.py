from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.fix_effect import FixEffect
from typing import cast

if TYPE_CHECKING:
  from ..models.gains import Gains
  from ..models.picture import Picture





T = TypeVar("T", bound="FixPreview")



@_attrs_define
class FixPreview:
    """ The fix tried on the screen before it reaches you: what it changed and the pictures before and after.

        Attributes:
            applied (bool):
            improves (bool):
            summary (str):
            effects (list[FixEffect]):
            before (None | Picture):
            after (None | Picture):
            gains (Gains):
     """

    applied: bool
    improves: bool
    summary: str
    effects: list[FixEffect]
    before: None | Picture
    after: None | Picture
    gains: Gains
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.gains import Gains # noqa: PLC0415
        from ..models.picture import Picture # noqa: PLC0415
        applied = self.applied

        improves = self.improves

        summary = self.summary

        effects = []
        for effects_item_data in self.effects:
            effects_item = effects_item_data.value
            effects.append(effects_item)



        before: dict[str, Any] | None
        if isinstance(self.before, Picture):
            before = self.before.to_dict()
        else:
            before = self.before

        after: dict[str, Any] | None
        if isinstance(self.after, Picture):
            after = self.after.to_dict()
        else:
            after = self.after

        gains = self.gains.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "applied": applied,
            "improves": improves,
            "summary": summary,
            "effects": effects,
            "before": before,
            "after": after,
            "gains": gains,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.gains import Gains # noqa: PLC0415
        from ..models.picture import Picture # noqa: PLC0415
        d = dict(src_dict)
        applied = d.pop("applied")

        improves = d.pop("improves")

        summary = d.pop("summary")

        effects = []
        _effects = d.pop("effects")
        for effects_item_data in (_effects):
            effects_item = FixEffect(effects_item_data)



            effects.append(effects_item)


        def _parse_before(data: object) -> None | Picture:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                before_type_0 = Picture.from_dict(data)



                return before_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Picture, data)

        before = _parse_before(d.pop("before"))


        def _parse_after(data: object) -> None | Picture:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                after_type_0 = Picture.from_dict(data)



                return after_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Picture, data)

        after = _parse_after(d.pop("after"))


        gains = Gains.from_dict(d.pop("gains"))




        fix_preview = cls(
            applied=applied,
            improves=improves,
            summary=summary,
            effects=effects,
            before=before,
            after=after,
            gains=gains,
        )


        fix_preview.additional_properties = d
        return fix_preview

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
