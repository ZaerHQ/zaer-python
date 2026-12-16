from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="Answered")



@_attrs_define
class Answered:
    """ 
        Attributes:
            ack_ms (float | None):
            result_ms (float | None):
            felt (None | str):
     """

    ack_ms: float | None
    result_ms: float | None
    felt: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        ack_ms: float | None
        ack_ms = self.ack_ms

        result_ms: float | None
        result_ms = self.result_ms

        felt: None | str
        felt = self.felt


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "ack_ms": ack_ms,
            "result_ms": result_ms,
            "felt": felt,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_ack_ms(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        ack_ms = _parse_ack_ms(d.pop("ack_ms"))


        def _parse_result_ms(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        result_ms = _parse_result_ms(d.pop("result_ms"))


        def _parse_felt(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        felt = _parse_felt(d.pop("felt"))


        answered = cls(
            ack_ms=ack_ms,
            result_ms=result_ms,
            felt=felt,
        )


        answered.additional_properties = d
        return answered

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
