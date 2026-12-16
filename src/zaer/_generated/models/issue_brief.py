from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.issue_group import IssueGroup
from ..models.issue_status import IssueStatus
from ..models.severity import Severity






T = TypeVar("T", bound="IssueBrief")



@_attrs_define
class IssueBrief:
    """ 
        Attributes:
            id (str): `iss_...`
            group (IssueGroup):
            severity (Severity):
            title (str): (site)
            status (IssueStatus):
     """

    id: str
    group: IssueGroup
    severity: Severity
    title: str
    status: IssueStatus
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        group = self.group.value

        severity = self.severity.value

        title = self.title

        status = self.status.value


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "group": group,
            "severity": severity,
            "title": title,
            "status": status,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        group = IssueGroup(d.pop("group"))




        severity = Severity(d.pop("severity"))




        title = d.pop("title")

        status = IssueStatus(d.pop("status"))




        issue_brief = cls(
            id=id,
            group=group,
            severity=severity,
            title=title,
            status=status,
        )


        issue_brief.additional_properties = d
        return issue_brief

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
