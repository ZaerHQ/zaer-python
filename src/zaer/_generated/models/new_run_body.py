from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.access import Access
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.account_body import AccountBody
  from ..models.from_live_body import FromLiveBody
  from ..models.visitor_setup_body import VisitorSetupBody





T = TypeVar("T", bound="NewRunBody")



@_attrs_define
class NewRunBody:
    """ 
        Attributes:
            address (str): The page visitors start from.
            goal (None | str | Unset):
            visitors (VisitorSetupBody | Unset):
            access (Access | None | Unset): Left out: full on the team's products, else look_only.
            test_account (AccountBody | None | Unset):
            coupon (None | str | Unset):
            keep_pictures_inside (bool | Unset):  Default: False.
            from_live (FromLiveBody | None | Unset): Needs `read_live` too.
     """

    address: str
    goal: None | str | Unset = UNSET
    visitors: VisitorSetupBody | Unset = UNSET
    access: Access | None | Unset = UNSET
    test_account: AccountBody | None | Unset = UNSET
    coupon: None | str | Unset = UNSET
    keep_pictures_inside: bool | Unset = False
    from_live: FromLiveBody | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.account_body import AccountBody # noqa: PLC0415
        from ..models.from_live_body import FromLiveBody # noqa: PLC0415
        from ..models.visitor_setup_body import VisitorSetupBody # noqa: PLC0415
        address = self.address

        goal: None | str | Unset
        if isinstance(self.goal, Unset):
            goal = UNSET
        else:
            goal = self.goal

        visitors: dict[str, Any] | Unset = UNSET
        if not isinstance(self.visitors, Unset):
            visitors = self.visitors.to_dict()

        access: None | str | Unset
        if isinstance(self.access, Unset):
            access = UNSET
        elif isinstance(self.access, Access):
            access = self.access.value
        else:
            access = self.access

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

        keep_pictures_inside = self.keep_pictures_inside

        from_live: dict[str, Any] | None | Unset
        if isinstance(self.from_live, Unset):
            from_live = UNSET
        elif isinstance(self.from_live, FromLiveBody):
            from_live = self.from_live.to_dict()
        else:
            from_live = self.from_live


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "address": address,
        })
        if goal is not UNSET:
            field_dict["goal"] = goal
        if visitors is not UNSET:
            field_dict["visitors"] = visitors
        if access is not UNSET:
            field_dict["access"] = access
        if test_account is not UNSET:
            field_dict["test_account"] = test_account
        if coupon is not UNSET:
            field_dict["coupon"] = coupon
        if keep_pictures_inside is not UNSET:
            field_dict["keep_pictures_inside"] = keep_pictures_inside
        if from_live is not UNSET:
            field_dict["from_live"] = from_live

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.account_body import AccountBody # noqa: PLC0415
        from ..models.from_live_body import FromLiveBody # noqa: PLC0415
        from ..models.visitor_setup_body import VisitorSetupBody # noqa: PLC0415
        d = dict(src_dict)
        address = d.pop("address")

        def _parse_goal(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        goal = _parse_goal(d.pop("goal", UNSET))


        _visitors = d.pop("visitors", UNSET)
        visitors: VisitorSetupBody | Unset
        if isinstance(_visitors,  Unset):
            visitors = UNSET
        else:
            visitors = VisitorSetupBody.from_dict(_visitors)




        def _parse_access(data: object) -> Access | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                access_type_0 = Access(data)



                return access_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Access | None | Unset, data)

        access = _parse_access(d.pop("access", UNSET))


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


        keep_pictures_inside = d.pop("keep_pictures_inside", UNSET)

        def _parse_from_live(data: object) -> FromLiveBody | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                from_live_type_0 = FromLiveBody.from_dict(data)



                return from_live_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(FromLiveBody | None | Unset, data)

        from_live = _parse_from_live(d.pop("from_live", UNSET))


        new_run_body = cls(
            address=address,
            goal=goal,
            visitors=visitors,
            access=access,
            test_account=test_account,
            coupon=coupon,
            keep_pictures_inside=keep_pictures_inside,
            from_live=from_live,
        )


        new_run_body.additional_properties = d
        return new_run_body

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
