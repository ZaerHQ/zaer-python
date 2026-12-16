from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.webhook_event import WebhookEvent
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.picture_check_finished_data import PictureCheckFinishedData





T = TypeVar("T", bound="PictureCheckFinishedMessage")



@_attrs_define
class PictureCheckFinishedMessage:
    """ 
        Attributes:
            id (str): `evt_...`
            created_at (datetime.datetime):
            type_ (WebhookEvent):
            data (PictureCheckFinishedData):
     """

    id: str
    created_at: datetime.datetime
    type_: WebhookEvent
    data: PictureCheckFinishedData
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.picture_check_finished_data import PictureCheckFinishedData # noqa: PLC0415
        id = self.id

        created_at = self.created_at.isoformat()

        type_ = self.type_.value

        data = self.data.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "created_at": created_at,
            "type": type_,
            "data": data,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.picture_check_finished_data import PictureCheckFinishedData # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))




        type_ = WebhookEvent(d.pop("type"))




        data = PictureCheckFinishedData.from_dict(d.pop("data"))




        picture_check_finished_message = cls(
            id=id,
            created_at=created_at,
            type_=type_,
            data=data,
        )


        picture_check_finished_message.additional_properties = d
        return picture_check_finished_message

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
