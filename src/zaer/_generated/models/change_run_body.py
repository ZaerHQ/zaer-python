from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.account_body import AccountBody
  from ..models.visitor_setup_body import VisitorSetupBody





T = TypeVar("T", bound="ChangeRunBody")



@_attrs_define
class ChangeRunBody:
    """ Only the fields sent change. Never the address.

        Attributes:
            goal (None | str | Unset):
            visitors (None | Unset | VisitorSetupBody):
            test_account (AccountBody | None | Unset):
            coupon (None | str | Unset):
            keep_pictures_inside (bool | None | Unset):
     """

    goal: None | str | Unset = UNSET
    visitors: None | Unset | VisitorSetupBody = UNSET
    test_account: AccountBody | None | Unset = UNSET
    coupon: None | str | Unset = UNSET
    keep_pictures_inside: bool | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.account_body import AccountBody # noqa: PLC0415
        from ..models.visitor_setup_body import VisitorSetupBody # noqa: PLC0415
        goal: None | str | Unset
        if isinstance(self.goal, Unset):
            goal = UNSET
        else:
            goal = self.goal

        visitors: dict[str, Any] | None | Unset
        if isinstance(self.visitors, Unset):
            visitors = UNSET
        elif isinstance(self.visitors, VisitorSetupBody):
            visitors = self.visitors.to_dict()
        else:
            visitors = self.visitors

        test_account: dict[str, Any] | None | Unset
        if isinstance(self.test_account, Unset):
            test_account = UNSET
        elif isinstance(self.test_account, AccountBody):
            test_account = self.test_account.to_dict()
        else:
            test_account = self.test_account

        coupon: None | str | Unset
        if isinstance(self.coupon, Unset):
            coupon = UNSET
        else:
            coupon = self.coupon

        keep_pictures_inside: bool | None | Unset
        if isinstance(self.keep_pictures_inside, Unset):
            keep_pictures_inside = UNSET
        else:
            keep_pictures_inside = self.keep_pictures_inside


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if goal is not UNSET:
            field_dict["goal"] = goal
        if visitors is not UNSET:
            field_dict["visitors"] = visitors
        if test_account is not UNSET:
            field_dict["test_account"] = test_account
        if coupon is not UNSET:
            field_dict["coupon"] = coupon
        if keep_pictures_inside is not UNSET:
            field_dict["keep_pictures_inside"] = keep_pictures_inside

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.account_body import AccountBody # noqa: PLC0415
        from ..models.visitor_setup_body import VisitorSetupBody # noqa: PLC0415
        d = dict(src_dict)
        def _parse_goal(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        goal = _parse_goal(d.pop("goal", UNSET))


        def _parse_visitors(data: object) -> None | Unset | VisitorSetupBody:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                visitors_type_0 = VisitorSetupBody.from_dict(data)



                return visitors_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | VisitorSetupBody, data)

        visitors = _parse_visitors(d.pop("visitors", UNSET))


        def _parse_test_account(data: object) -> AccountBody | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                test_account_type_0 = AccountBody.from_dict(data)



                return test_account_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AccountBody | None | Unset, data)

        test_account = _parse_test_account(d.pop("test_account", UNSET))


        def _parse_coupon(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        coupon = _parse_coupon(d.pop("coupon", UNSET))


        def _parse_keep_pictures_inside(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        keep_pictures_inside = _parse_keep_pictures_inside(d.pop("keep_pictures_inside", UNSET))


        change_run_body = cls(
            goal=goal,
            visitors=visitors,
            test_account=test_account,
            coupon=coupon,
            keep_pictures_inside=keep_pictures_inside,
        )


        change_run_body.additional_properties = d
        return change_run_body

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
