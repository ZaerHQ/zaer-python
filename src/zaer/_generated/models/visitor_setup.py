from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.visitor_choice import VisitorChoice
from typing import cast

if TYPE_CHECKING:
  from ..models.visitor_settings import VisitorSettings





T = TypeVar("T", bound="VisitorSetup")



@_attrs_define
class VisitorSetup:
    """ 
        Attributes:
            count (int):
            phones (int):
            tablets (int):
            choose (VisitorChoice):
            description (None | str):
            each (list[VisitorSettings]):
     """

    count: int
    phones: int
    tablets: int
    choose: VisitorChoice
    description: None | str
    each: list[VisitorSettings]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.visitor_settings import VisitorSettings # noqa: PLC0415
        count = self.count

        phones = self.phones

        tablets = self.tablets

        choose = self.choose.value

        description: None | str
        description = self.description

        each = []
        for each_item_data in self.each:
            each_item = each_item_data.to_dict()
            each.append(each_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "count": count,
            "phones": phones,
            "tablets": tablets,
            "choose": choose,
            "description": description,
            "each": each,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.visitor_settings import VisitorSettings # noqa: PLC0415
        d = dict(src_dict)
        count = d.pop("count")

        phones = d.pop("phones")

        tablets = d.pop("tablets")

        choose = VisitorChoice(d.pop("choose"))




        def _parse_description(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        description = _parse_description(d.pop("description"))


        each = []
        _each = d.pop("each")
        for each_item_data in (_each):
            each_item = VisitorSettings.from_dict(each_item_data)



            each.append(each_item)


        visitor_setup = cls(
            count=count,
            phones=phones,
            tablets=tablets,
            choose=choose,
            description=description,
            each=each,
        )


        visitor_setup.additional_properties = d
        return visitor_setup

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
