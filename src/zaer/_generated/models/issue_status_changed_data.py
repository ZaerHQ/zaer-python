from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.issue_status import IssueStatus
from ..models.started_by import StartedBy






T = TypeVar("T", bound="IssueStatusChangedData")



@_attrs_define
class IssueStatusChangedData:
    """ 
        Attributes:
            run_id (str):
            issue_id (str):
            status (IssueStatus):
            by (StartedBy):
     """

    run_id: str
    issue_id: str
    status: IssueStatus
    by: StartedBy
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        run_id = self.run_id

        issue_id = self.issue_id

        status = self.status.value

        by = self.by.value


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "run_id": run_id,
            "issue_id": issue_id,
            "status": status,
            "by": by,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        run_id = d.pop("run_id")

        issue_id = d.pop("issue_id")

        status = IssueStatus(d.pop("status"))




        by = StartedBy(d.pop("by"))




        issue_status_changed_data = cls(
            run_id=run_id,
            issue_id=issue_id,
            status=status,
            by=by,
        )


        issue_status_changed_data.additional_properties = d
        return issue_status_changed_data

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
