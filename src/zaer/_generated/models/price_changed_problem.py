from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.problem_code import ProblemCode






T = TypeVar("T", bound="PriceChangedProblem")



@_attrs_define
class PriceChangedProblem:
    """ 409 `price_changed`: `max_price_cents` is under the price now. Nothing was spent.

        Attributes:
            type_ (str): A page that explains the code: https://zaer.ai/developers/errors#<code>.
            title (str): The code in words. Never changes.
            status (int):
            code (ProblemCode): The `code` of an error: stable, safe to branch on.
            detail (str): One sentence about this time.
            request_id (str): As the `Zaer-Request-Id` header: quote it to Support.
            price_cents (int):
            currency (str):
     """

    type_: str
    title: str
    status: int
    code: ProblemCode
    detail: str
    request_id: str
    price_cents: int
    currency: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        title = self.title

        status = self.status

        code = self.code.value

        detail = self.detail

        request_id = self.request_id

        price_cents = self.price_cents

        currency = self.currency


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "type": type_,
            "title": title,
            "status": status,
            "code": code,
            "detail": detail,
            "request_id": request_id,
            "price_cents": price_cents,
            "currency": currency,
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

        price_cents = d.pop("price_cents")

        currency = d.pop("currency")

        price_changed_problem = cls(
            type_=type_,
            title=title,
            status=status,
            code=code,
            detail=detail,
            request_id=request_id,
            price_cents=price_cents,
            currency=currency,
        )


        price_changed_problem.additional_properties = d
        return price_changed_problem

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
