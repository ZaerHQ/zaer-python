from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.typed_keys_item import TypedKeysItem





T = TypeVar("T", bound="Typed")



@_attrs_define
class Typed:
    """ 
        Attributes:
            text (str):
            secret (bool):
            keys (list[TypedKeysItem]):
            corrections (int):
            pauses (int):
            duration_ms (float):
     """

    text: str
    secret: bool
    keys: list[TypedKeysItem]
    corrections: int
    pauses: int
    duration_ms: float
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.typed_keys_item import TypedKeysItem # noqa: PLC0415
        text = self.text

        secret = self.secret

        keys = []
        for keys_item_data in self.keys:
            keys_item = keys_item_data.to_dict()
            keys.append(keys_item)



        corrections = self.corrections

        pauses = self.pauses

        duration_ms = self.duration_ms


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "text": text,
            "secret": secret,
            "keys": keys,
            "corrections": corrections,
            "pauses": pauses,
            "duration_ms": duration_ms,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.typed_keys_item import TypedKeysItem # noqa: PLC0415
        d = dict(src_dict)
        text = d.pop("text")

        secret = d.pop("secret")

        keys = []
        _keys = d.pop("keys")
        for keys_item_data in (_keys):
            keys_item = TypedKeysItem.from_dict(keys_item_data)



            keys.append(keys_item)


        corrections = d.pop("corrections")

        pauses = d.pop("pauses")

        duration_ms = d.pop("duration_ms")

        typed = cls(
            text=text,
            secret=secret,
            keys=keys,
            corrections=corrections,
            pauses=pauses,
            duration_ms=duration_ms,
        )


        typed.additional_properties = d
        return typed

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
