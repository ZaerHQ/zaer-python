from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.age_group import AgeGroup
from ..models.device import Device
from ..models.familiarity import Familiarity
from ..models.patience import Patience
from typing import cast






T = TypeVar("T", bound="VisitorSettings")



@_attrs_define
class VisitorSettings:
    """ 
        Attributes:
            name (None | str):
            description (None | str):
            age (AgeGroup | None):
            device (Device | None):
            languages (list[str] | None):
            patience (None | Patience):
            familiarity (Familiarity | None):
            nationality (None | str):
     """

    name: None | str
    description: None | str
    age: AgeGroup | None
    device: Device | None
    languages: list[str] | None
    patience: None | Patience
    familiarity: Familiarity | None
    nationality: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        name: None | str
        name = self.name

        description: None | str
        description = self.description

        age: None | str
        if isinstance(self.age, AgeGroup):
            age = self.age.value
        else:
            age = self.age

        device: None | str
        if isinstance(self.device, Device):
            device = self.device.value
        else:
            device = self.device

        languages: list[str] | None
        if isinstance(self.languages, list):
            languages = self.languages


        else:
            languages = self.languages

        patience: None | str
        if isinstance(self.patience, Patience):
            patience = self.patience.value
        else:
            patience = self.patience

        familiarity: None | str
        if isinstance(self.familiarity, Familiarity):
            familiarity = self.familiarity.value
        else:
            familiarity = self.familiarity

        nationality: None | str
        nationality = self.nationality


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "name": name,
            "description": description,
            "age": age,
            "device": device,
            "languages": languages,
            "patience": patience,
            "familiarity": familiarity,
            "nationality": nationality,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))


        def _parse_description(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        description = _parse_description(d.pop("description"))


        def _parse_age(data: object) -> AgeGroup | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                age_type_0 = AgeGroup(data)



                return age_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AgeGroup | None, data)

        age = _parse_age(d.pop("age"))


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


        def _parse_languages(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                languages_type_0 = cast(list[str], data)

                return languages_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        languages = _parse_languages(d.pop("languages"))


        def _parse_patience(data: object) -> None | Patience:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                patience_type_0 = Patience(data)



                return patience_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Patience, data)

        patience = _parse_patience(d.pop("patience"))


        def _parse_familiarity(data: object) -> Familiarity | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                familiarity_type_0 = Familiarity(data)



                return familiarity_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Familiarity | None, data)

        familiarity = _parse_familiarity(d.pop("familiarity"))


        def _parse_nationality(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        nationality = _parse_nationality(d.pop("nationality"))


        visitor_settings = cls(
            name=name,
            description=description,
            age=age,
            device=device,
            languages=languages,
            patience=patience,
            familiarity=familiarity,
            nationality=nationality,
        )


        visitor_settings.additional_properties = d
        return visitor_settings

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
