from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.draft_limit import DraftLimit
from ..models.problem_code import ProblemCode
from typing import cast
import datetime






T = TypeVar("T", bound="DraftLimitProblem")



@_attrs_define
class DraftLimitProblem:
    """ 429 `draft_limit`: 5 open drafts, or 20 new ones today.

        Attributes:
            type_ (str): A page that explains the code: https://zaer.ai/developers/errors#<code>.
            title (str): The code in words. Never changes.
            status (int):
            code (ProblemCode): The `code` of an error: stable, safe to branch on.
            detail (str): One sentence about this time.
            request_id (str): As the `Zaer-Request-Id` header: quote it to Support.
            which (DraftLimit): Which draft limit a new draft passed (`draft_limit`'s `which`).
            retry_at (datetime.datetime | None):
     """

    type_: str
    title: str
    status: int
    code: ProblemCode
    detail: str
    request_id: str
    which: DraftLimit
    retry_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        title = self.title

        status = self.status

        code = self.code.value

        detail = self.detail

        request_id = self.request_id

        which = self.which.value

        retry_at: None | str
        if isinstance(self.retry_at, datetime.datetime):
            retry_at = self.retry_at.isoformat()
        else:
            retry_at = self.retry_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "type": type_,
            "title": title,
            "status": status,
            "code": code,
            "detail": detail,
            "request_id": request_id,
            "which": which,
            "retry_at": retry_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = d.pop("type")

        title = d.pop("title")

        status = d.pop("status")

        code = ProblemCode(d.pop("code"))




        detail = d.pop("detail")

        request_id = d.pop("request_id")

        which = DraftLimit(d.pop("which"))




        def _parse_retry_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                retry_at_type_0 = datetime.datetime.fromisoformat(data)



                return retry_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        retry_at = _parse_retry_at(d.pop("retry_at"))


        draft_limit_problem = cls(
            type_=type_,
            title=title,
            status=status,
            code=code,
            detail=detail,
            request_id=request_id,
            which=which,
            retry_at=retry_at,
        )


        draft_limit_problem.additional_properties = d
        return draft_limit_problem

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
