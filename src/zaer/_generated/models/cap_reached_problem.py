from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.cap_owner import CapOwner
from ..models.problem_code import ProblemCode






T = TypeVar("T", bound="CapReachedProblem")



@_attrs_define
class CapReachedProblem:
    """ 402 `cap_reached`: the monthly cap would be passed.

        Attributes:
            type_ (str): A page that explains the code: https://zaer.ai/developers/errors#<code>.
            title (str): The code in words. Never changes.
            status (int):
            code (ProblemCode): The `code` of an error: stable, safe to branch on.
            detail (str): One sentence about this time.
            request_id (str): As the `Zaer-Request-Id` header: quote it to Support.
            cap_cents (int):
            spent_cents (int):
            left_cents (int):
            currency (str):
            whose (CapOwner): Whose monthly cap a spend would pass (`cap_reached`'s `whose`).
     """

    type_: str
    title: str
    status: int
    code: ProblemCode
    detail: str
    request_id: str
    cap_cents: int
    spent_cents: int
    left_cents: int
    currency: str
    whose: CapOwner
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        title = self.title

        status = self.status

        code = self.code.value

        detail = self.detail

        request_id = self.request_id

        cap_cents = self.cap_cents

        spent_cents = self.spent_cents

        left_cents = self.left_cents

        currency = self.currency

        whose = self.whose.value


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "type": type_,
            "title": title,
            "status": status,
            "code": code,
            "detail": detail,
            "request_id": request_id,
            "cap_cents": cap_cents,
            "spent_cents": spent_cents,
            "left_cents": left_cents,
            "currency": currency,
            "whose": whose,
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

        cap_cents = d.pop("cap_cents")

        spent_cents = d.pop("spent_cents")

        left_cents = d.pop("left_cents")

        currency = d.pop("currency")

        whose = CapOwner(d.pop("whose"))




        cap_reached_problem = cls(
            type_=type_,
            title=title,
            status=status,
            code=code,
            detail=detail,
            request_id=request_id,
            cap_cents=cap_cents,
            spent_cents=spent_cents,
            left_cents=left_cents,
            currency=currency,
            whose=whose,
        )


        cap_reached_problem.additional_properties = d
        return cap_reached_problem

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
