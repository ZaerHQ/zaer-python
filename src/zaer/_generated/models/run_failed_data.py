from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.refusal import Refusal
from ..models.run_failure import RunFailure
from typing import cast






T = TypeVar("T", bound="RunFailedData")



@_attrs_define
class RunFailedData:
    """ 
        Attributes:
            run_id (str):
            state (str):
            failure (None | RunFailure):
            refusal (None | Refusal):
            counts (bool):
     """

    run_id: str
    state: str
    failure: None | RunFailure
    refusal: None | Refusal
    counts: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        run_id = self.run_id

        state = self.state

        failure: None | str
        if isinstance(self.failure, RunFailure):
            failure = self.failure.value
        else:
            failure = self.failure

        refusal: None | str
        if isinstance(self.refusal, Refusal):
            refusal = self.refusal.value
        else:
            refusal = self.refusal

        counts = self.counts


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "run_id": run_id,
            "state": state,
            "failure": failure,
            "refusal": refusal,
            "counts": counts,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        run_id = d.pop("run_id")

        state = d.pop("state")

        def _parse_failure(data: object) -> None | RunFailure:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                failure_type_0 = RunFailure(data)



                return failure_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RunFailure, data)

        failure = _parse_failure(d.pop("failure"))


        def _parse_refusal(data: object) -> None | Refusal:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                refusal_type_0 = Refusal(data)



                return refusal_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Refusal, data)

        refusal = _parse_refusal(d.pop("refusal"))


        counts = d.pop("counts")

        run_failed_data = cls(
            run_id=run_id,
            state=state,
            failure=failure,
            refusal=refusal,
            counts=counts,
        )


        run_failed_data.additional_properties = d
        return run_failed_data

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
