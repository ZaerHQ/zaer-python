from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.issue_status import IssueStatus
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.verdict_in import VerdictIn





T = TypeVar("T", bound="IssueChangeIn")



@_attrs_define
class IssueChangeIn:
    """ Only what changes. `ignored` needs a comment of 1 to 500 characters.

        Attributes:
            status (IssueStatus | None | Unset):
            comment (None | str | Unset):
            check_again (bool | None | Unset):
            was_this_right (None | Unset | VerdictIn):
     """

    status: IssueStatus | None | Unset = UNSET
    comment: None | str | Unset = UNSET
    check_again: bool | None | Unset = UNSET
    was_this_right: None | Unset | VerdictIn = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.verdict_in import VerdictIn # noqa: PLC0415
        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        elif isinstance(self.status, IssueStatus):
            status = self.status.value
        else:
            status = self.status

        comment: None | str | Unset
        if isinstance(self.comment, Unset):
            comment = UNSET
        else:
            comment = self.comment

        check_again: bool | None | Unset
        if isinstance(self.check_again, Unset):
            check_again = UNSET
        else:
            check_again = self.check_again

        was_this_right: dict[str, Any] | None | Unset
        if isinstance(self.was_this_right, Unset):
            was_this_right = UNSET
        elif isinstance(self.was_this_right, VerdictIn):
            was_this_right = self.was_this_right.to_dict()
        else:
            was_this_right = self.was_this_right


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if status is not UNSET:
            field_dict["status"] = status
        if comment is not UNSET:
            field_dict["comment"] = comment
        if check_again is not UNSET:
            field_dict["check_again"] = check_again
        if was_this_right is not UNSET:
            field_dict["was_this_right"] = was_this_right

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.verdict_in import VerdictIn # noqa: PLC0415
        d = dict(src_dict)
        def _parse_status(data: object) -> IssueStatus | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                status_type_0 = IssueStatus(data)



                return status_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(IssueStatus | None | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_comment(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        comment = _parse_comment(d.pop("comment", UNSET))


        def _parse_check_again(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        check_again = _parse_check_again(d.pop("check_again", UNSET))


        def _parse_was_this_right(data: object) -> None | Unset | VerdictIn:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                was_this_right_type_0 = VerdictIn.from_dict(data)



                return was_this_right_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | VerdictIn, data)

        was_this_right = _parse_was_this_right(d.pop("was_this_right", UNSET))


        issue_change_in = cls(
            status=status,
            comment=comment,
            check_again=check_again,
            was_this_right=was_this_right,
        )


        issue_change_in.additional_properties = d
        return issue_change_in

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
