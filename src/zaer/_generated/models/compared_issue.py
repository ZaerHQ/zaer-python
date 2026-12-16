from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.issue_change import IssueChange
from ..models.severity import Severity
from typing import cast

if TYPE_CHECKING:
  from ..models.page_ref import PageRef





T = TypeVar("T", bound="ComparedIssue")



@_attrs_define
class ComparedIssue:
    """ 
        Attributes:
            change (IssueChange):
            title (str):
            severity (Severity):
            element (None | str): (site)
            rule (None | str):
            before_ids (list[str]):
            after_ids (list[str]):
            pages (list[PageRef]):
     """

    change: IssueChange
    title: str
    severity: Severity
    element: None | str
    rule: None | str
    before_ids: list[str]
    after_ids: list[str]
    pages: list[PageRef]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.page_ref import PageRef # noqa: PLC0415
        change = self.change.value

        title = self.title

        severity = self.severity.value

        element: None | str
        element = self.element

        rule: None | str
        rule = self.rule

        before_ids = self.before_ids



        after_ids = self.after_ids



        pages = []
        for pages_item_data in self.pages:
            pages_item = pages_item_data.to_dict()
            pages.append(pages_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "change": change,
            "title": title,
            "severity": severity,
            "element": element,
            "rule": rule,
            "before_ids": before_ids,
            "after_ids": after_ids,
            "pages": pages,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.page_ref import PageRef # noqa: PLC0415
        d = dict(src_dict)
        change = IssueChange(d.pop("change"))




        title = d.pop("title")

        severity = Severity(d.pop("severity"))




        def _parse_element(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        element = _parse_element(d.pop("element"))


        def _parse_rule(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        rule = _parse_rule(d.pop("rule"))


        before_ids = cast(list[str], d.pop("before_ids"))


        after_ids = cast(list[str], d.pop("after_ids"))


        pages = []
        _pages = d.pop("pages")
        for pages_item_data in (_pages):
            pages_item = PageRef.from_dict(pages_item_data)



            pages.append(pages_item)


        compared_issue = cls(
            change=change,
            title=title,
            severity=severity,
            element=element,
            rule=rule,
            before_ids=before_ids,
            after_ids=after_ids,
            pages=pages,
        )


        compared_issue.additional_properties = d
        return compared_issue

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
