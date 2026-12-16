from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.age_group import AgeGroup
from typing import cast






T = TypeVar("T", bound="Traits")



@_attrs_define
class Traits:
    """ The visitor's traits as Zaer set them. A trait an older report didn't keep is null.

        Attributes:
            typing_skill (None | str):
            age_group (AgeGroup | None):
            motor (None | str):
            patience (None | str):
            familiarity (None | str):
            skepticism (None | str):
            urgency (None | str):
            vision (None | str):
            color_vision (None | str):
     """

    typing_skill: None | str
    age_group: AgeGroup | None
    motor: None | str
    patience: None | str
    familiarity: None | str
    skepticism: None | str
    urgency: None | str
    vision: None | str
    color_vision: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        typing_skill: None | str
        typing_skill = self.typing_skill

        age_group: None | str
        if isinstance(self.age_group, AgeGroup):
            age_group = self.age_group.value
        else:
            age_group = self.age_group

        motor: None | str
        motor = self.motor

        patience: None | str
        patience = self.patience

        familiarity: None | str
        familiarity = self.familiarity

        skepticism: None | str
        skepticism = self.skepticism

        urgency: None | str
        urgency = self.urgency

        vision: None | str
        vision = self.vision

        color_vision: None | str
        color_vision = self.color_vision


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "typing_skill": typing_skill,
            "age_group": age_group,
            "motor": motor,
            "patience": patience,
            "familiarity": familiarity,
            "skepticism": skepticism,
            "urgency": urgency,
            "vision": vision,
            "color_vision": color_vision,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_typing_skill(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        typing_skill = _parse_typing_skill(d.pop("typing_skill"))


        def _parse_age_group(data: object) -> AgeGroup | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                age_group_type_0 = AgeGroup(data)



                return age_group_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AgeGroup | None, data)

        age_group = _parse_age_group(d.pop("age_group"))


        def _parse_motor(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        motor = _parse_motor(d.pop("motor"))


        def _parse_patience(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        patience = _parse_patience(d.pop("patience"))


        def _parse_familiarity(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        familiarity = _parse_familiarity(d.pop("familiarity"))


        def _parse_skepticism(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        skepticism = _parse_skepticism(d.pop("skepticism"))


        def _parse_urgency(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        urgency = _parse_urgency(d.pop("urgency"))


        def _parse_vision(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        vision = _parse_vision(d.pop("vision"))


        def _parse_color_vision(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        color_vision = _parse_color_vision(d.pop("color_vision"))


        traits = cls(
            typing_skill=typing_skill,
            age_group=age_group,
            motor=motor,
            patience=patience,
            familiarity=familiarity,
            skepticism=skepticism,
            urgency=urgency,
            vision=vision,
            color_vision=color_vision,
        )


        traits.additional_properties = d
        return traits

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
