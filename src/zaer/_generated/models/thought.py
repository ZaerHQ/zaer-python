from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.clarity import Clarity
from ..models.trust import Trust
from typing import cast






T = TypeVar("T", bound="Thought")



@_attrs_define
class Thought:
    """ 
        Attributes:
            saw (str):
            felt (str):
            clarity (Clarity):
            trust (Trust):
            language (str):
            saw_original (None | str):
            felt_original (None | str):
     """

    saw: str
    felt: str
    clarity: Clarity
    trust: Trust
    language: str
    saw_original: None | str
    felt_original: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        saw = self.saw

        felt = self.felt

        clarity = self.clarity.value

        trust = self.trust.value

        language = self.language

        saw_original: None | str
        saw_original = self.saw_original

        felt_original: None | str
        felt_original = self.felt_original


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "saw": saw,
            "felt": felt,
            "clarity": clarity,
            "trust": trust,
            "language": language,
            "saw_original": saw_original,
            "felt_original": felt_original,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        saw = d.pop("saw")

        felt = d.pop("felt")

        clarity = Clarity(d.pop("clarity"))




        trust = Trust(d.pop("trust"))




        language = d.pop("language")

        def _parse_saw_original(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        saw_original = _parse_saw_original(d.pop("saw_original"))


        def _parse_felt_original(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        felt_original = _parse_felt_original(d.pop("felt_original"))


        thought = cls(
            saw=saw,
            felt=felt,
            clarity=clarity,
            trust=trust,
            language=language,
            saw_original=saw_original,
            felt_original=felt_original,
        )


        thought.additional_properties = d
        return thought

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
