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
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="VisitorSettingsBody")



@_attrs_define
class VisitorSettingsBody:
    """ One visitor as you set them; anything left out, Zaer fills.

        Attributes:
            name (None | str | Unset):
            description (None | str | Unset):
            age (AgeGroup | None | Unset):
            device (Device | None | Unset):
            languages (list[str] | None | Unset): BCP-47 tags: ['ar', 'en'].
            patience (None | Patience | Unset):
            familiarity (Familiarity | None | Unset):
            nationality (None | str | Unset):
     """

    name: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    age: AgeGroup | None | Unset = UNSET
    device: Device | None | Unset = UNSET
    languages: list[str] | None | Unset = UNSET
    patience: None | Patience | Unset = UNSET
    familiarity: Familiarity | None | Unset = UNSET
    nationality: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        age: None | str | Unset
        if isinstance(self.age, Unset):
            age = UNSET
        elif isinstance(self.age, AgeGroup):
            age = self.age.value
        else:
            age = self.age

        device: None | str | Unset
        if isinstance(self.device, Unset):
            device = UNSET
        elif isinstance(self.device, Device):
            device = self.device.value
        else:
            device = self.device

        languages: list[str] | None | Unset
        if isinstance(self.languages, Unset):
            languages = UNSET
        elif isinstance(self.languages, list):
            languages = self.languages


        else:
            languages = self.languages

        patience: None | str | Unset
        if isinstance(self.patience, Unset):
            patience = UNSET
        elif isinstance(self.patience, Patience):
            patience = self.patience.value
        else:
            patience = self.patience

        familiarity: None | str | Unset
        if isinstance(self.familiarity, Unset):
            familiarity = UNSET
        elif isinstance(self.familiarity, Familiarity):
            familiarity = self.familiarity.value
        else:
            familiarity = self.familiarity

        nationality: None | str | Unset
        if isinstance(self.nationality, Unset):
            nationality = UNSET
        else:
            nationality = self.nationality


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if age is not UNSET:
            field_dict["age"] = age
        if device is not UNSET:
            field_dict["device"] = device
        if languages is not UNSET:
            field_dict["languages"] = languages
        if patience is not UNSET:
            field_dict["patience"] = patience
        if familiarity is not UNSET:
            field_dict["familiarity"] = familiarity
        if nationality is not UNSET:
            field_dict["nationality"] = nationality

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        def _parse_age(data: object) -> AgeGroup | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                age_type_0 = AgeGroup(data)



                return age_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AgeGroup | None | Unset, data)

        age = _parse_age(d.pop("age", UNSET))


        def _parse_device(data: object) -> Device | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                device_type_0 = Device(data)



                return device_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Device | None | Unset, data)

        device = _parse_device(d.pop("device", UNSET))


        def _parse_languages(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                languages_type_0 = cast(list[str], data)

                return languages_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        languages = _parse_languages(d.pop("languages", UNSET))


        def _parse_patience(data: object) -> None | Patience | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                patience_type_0 = Patience(data)



                return patience_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Patience | Unset, data)

        patience = _parse_patience(d.pop("patience", UNSET))


        def _parse_familiarity(data: object) -> Familiarity | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                familiarity_type_0 = Familiarity(data)



                return familiarity_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Familiarity | None | Unset, data)

        familiarity = _parse_familiarity(d.pop("familiarity", UNSET))


        def _parse_nationality(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        nationality = _parse_nationality(d.pop("nationality", UNSET))


        visitor_settings_body = cls(
            name=name,
            description=description,
            age=age,
            device=device,
            languages=languages,
            patience=patience,
            familiarity=familiarity,
            nationality=nationality,
        )


        visitor_settings_body.additional_properties = d
        return visitor_settings_body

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
