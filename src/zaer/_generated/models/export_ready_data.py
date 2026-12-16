from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.export_format import ExportFormat
from ..models.export_state import ExportState






T = TypeVar("T", bound="ExportReadyData")



@_attrs_define
class ExportReadyData:
    """ 
        Attributes:
            run_id (str):
            export_id (str):
            format_ (ExportFormat):
            state (ExportState): `pending` while it is being made, then `ready` or `failed`.
     """

    run_id: str
    export_id: str
    format_: ExportFormat
    state: ExportState
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        run_id = self.run_id

        export_id = self.export_id

        format_ = self.format_.value

        state = self.state.value


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "run_id": run_id,
            "export_id": export_id,
            "format": format_,
            "state": state,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        run_id = d.pop("run_id")

        export_id = d.pop("export_id")

        format_ = ExportFormat(d.pop("format"))




        state = ExportState(d.pop("state"))




        export_ready_data = cls(
            run_id=run_id,
            export_id=export_id,
            format_=format_,
            state=state,
        )


        export_ready_data.additional_properties = d
        return export_ready_data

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
