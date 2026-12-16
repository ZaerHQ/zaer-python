from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.picture_type import PictureType
from ..models.upload_refusal import UploadRefusal
from ..models.upload_state import UploadState
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.upload_put_headers import UploadPutHeaders





T = TypeVar("T", bound="Upload")



@_attrs_define
class Upload:
    """ A picture upload: `PUT` the file to `put_url` with `put_headers` once, then read it until `ready` or `refused`.

        Attributes:
            id (str): `upl_...`
            state (UploadState):
            refusal (None | UploadRefusal):
            put_url (None | str): The one write link, for 15 minutes. Null once the file came.
            put_headers (UploadPutHeaders):
            expires_at (datetime.datetime): When the write link stops working.
            file_name (str):
            type_ (PictureType):
            width (int | None):
            height (int | None):
            bytes_ (int | None):
            max_bytes (int):
            max_pixels (int):
     """

    id: str
    state: UploadState
    refusal: None | UploadRefusal
    put_url: None | str
    put_headers: UploadPutHeaders
    expires_at: datetime.datetime
    file_name: str
    type_: PictureType
    width: int | None
    height: int | None
    bytes_: int | None
    max_bytes: int
    max_pixels: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.upload_put_headers import UploadPutHeaders # noqa: PLC0415
        id = self.id

        state = self.state.value

        refusal: None | str
        if isinstance(self.refusal, UploadRefusal):
            refusal = self.refusal.value
        else:
            refusal = self.refusal

        put_url: None | str
        put_url = self.put_url

        put_headers = self.put_headers.to_dict()

        expires_at = self.expires_at.isoformat()

        file_name = self.file_name

        type_ = self.type_.value

        width: int | None
        width = self.width

        height: int | None
        height = self.height

        bytes_: int | None
        bytes_ = self.bytes_

        max_bytes = self.max_bytes

        max_pixels = self.max_pixels


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "state": state,
            "refusal": refusal,
            "put_url": put_url,
            "put_headers": put_headers,
            "expires_at": expires_at,
            "file_name": file_name,
            "type": type_,
            "width": width,
            "height": height,
            "bytes": bytes_,
            "max_bytes": max_bytes,
            "max_pixels": max_pixels,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.upload_put_headers import UploadPutHeaders # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id")

        state = UploadState(d.pop("state"))




        def _parse_refusal(data: object) -> None | UploadRefusal:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                refusal_type_0 = UploadRefusal(data)



                return refusal_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UploadRefusal, data)

        refusal = _parse_refusal(d.pop("refusal"))


        def _parse_put_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        put_url = _parse_put_url(d.pop("put_url"))


        put_headers = UploadPutHeaders.from_dict(d.pop("put_headers"))




        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))




        file_name = d.pop("file_name")

        type_ = PictureType(d.pop("type"))




        def _parse_width(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        width = _parse_width(d.pop("width"))


        def _parse_height(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        height = _parse_height(d.pop("height"))


        def _parse_bytes_(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        bytes_ = _parse_bytes_(d.pop("bytes"))


        max_bytes = d.pop("max_bytes")

        max_pixels = d.pop("max_pixels")

        upload = cls(
            id=id,
            state=state,
            refusal=refusal,
            put_url=put_url,
            put_headers=put_headers,
            expires_at=expires_at,
            file_name=file_name,
            type_=type_,
            width=width,
            height=height,
            bytes_=bytes_,
            max_bytes=max_bytes,
            max_pixels=max_pixels,
        )


        upload.additional_properties = d
        return upload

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
