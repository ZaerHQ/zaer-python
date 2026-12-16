from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.price import Price
  from ..models.run_started_by import RunStartedBy





T = TypeVar("T", bound="RunStartedData")



@_attrs_define
class RunStartedData:
    """ 
        Attributes:
            run_id (str):
            state (str):
            price (Price):
            started_by (RunStartedBy):
     """

    run_id: str
    state: str
    price: Price
    started_by: RunStartedBy
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.price import Price # noqa: PLC0415
        from ..models.run_started_by import RunStartedBy # noqa: PLC0415
        run_id = self.run_id

        state = self.state

        price = self.price.to_dict()

        started_by = self.started_by.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "run_id": run_id,
            "state": state,
            "price": price,
            "started_by": started_by,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.price import Price # noqa: PLC0415
        from ..models.run_started_by import RunStartedBy # noqa: PLC0415
        d = dict(src_dict)
        run_id = d.pop("run_id")

        state = d.pop("state")

        price = Price.from_dict(d.pop("price"))




        started_by = RunStartedBy.from_dict(d.pop("started_by"))




        run_started_data = cls(
            run_id=run_id,
            state=state,
            price=price,
            started_by=started_by,
        )


        run_started_data.additional_properties = d
        return run_started_data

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
