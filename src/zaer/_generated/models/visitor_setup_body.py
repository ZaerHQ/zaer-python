from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.visitor_choice import VisitorChoice
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.visitor_settings_body import VisitorSettingsBody





T = TypeVar("T", bound="VisitorSetupBody")



@_attrs_define
class VisitorSetupBody:
    """ 
        Attributes:
            count (int | Unset):  Default: 10.
            phones (int | Unset):  Default: 0.
            tablets (int | Unset):  Default: 0.
            choose (VisitorChoice | Unset):
            description (None | str | Unset): With `describe`.
            each (list[VisitorSettingsBody] | Unset): With `each`: the first visitors in turn.
     """

    count: int | Unset = 10
    phones: int | Unset = 0
    tablets: int | Unset = 0
    choose: VisitorChoice | Unset = UNSET
    description: None | str | Unset = UNSET
    each: list[VisitorSettingsBody] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.visitor_settings_body import VisitorSettingsBody # noqa: PLC0415
        count = self.count

        phones = self.phones

        tablets = self.tablets

        choose: str | Unset = UNSET
        if not isinstance(self.choose, Unset):
            choose = self.choose.value


        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        each: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.each, Unset):
            each = []
            for each_item_data in self.each:
                each_item = each_item_data.to_dict()
                each.append(each_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if count is not UNSET:
            field_dict["count"] = count
        if phones is not UNSET:
            field_dict["phones"] = phones
        if tablets is not UNSET:
            field_dict["tablets"] = tablets
        if choose is not UNSET:
            field_dict["choose"] = choose
        if description is not UNSET:
            field_dict["description"] = description
        if each is not UNSET:
            field_dict["each"] = each

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.visitor_settings_body import VisitorSettingsBody # noqa: PLC0415
        d = dict(src_dict)
        count = d.pop("count", UNSET)

        phones = d.pop("phones", UNSET)

        tablets = d.pop("tablets", UNSET)

        _choose = d.pop("choose", UNSET)
        choose: VisitorChoice | Unset
        if isinstance(_choose,  Unset):
            choose = UNSET
        else:
            choose = VisitorChoice(_choose)




        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        _each = d.pop("each", UNSET)
        each: list[VisitorSettingsBody] | Unset = UNSET
        if _each is not UNSET:
            each = []
            for each_item_data in _each:
                each_item = VisitorSettingsBody.from_dict(each_item_data)



                each.append(each_item)


        visitor_setup_body = cls(
            count=count,
            phones=phones,
            tablets=tablets,
            choose=choose,
            description=description,
            each=each,
        )


        visitor_setup_body.additional_properties = d
        return visitor_setup_body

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
