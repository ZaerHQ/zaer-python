from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.content_devices_item import ContentDevicesItem
  from ..models.content_keywords_type_0 import ContentKeywordsType0
  from ..models.content_visitors_language_type_0 import ContentVisitorsLanguageType0
  from ..models.content_writing_type_0 import ContentWritingType0





T = TypeVar("T", bound="Content")



@_attrs_define
class Content:
    """ 
        Attributes:
            devices (list[ContentDevicesItem]):
            visitors_language (ContentVisitorsLanguageType0 | None):
            keywords (ContentKeywordsType0 | None):
            writing (ContentWritingType0 | None):
     """

    devices: list[ContentDevicesItem]
    visitors_language: ContentVisitorsLanguageType0 | None
    keywords: ContentKeywordsType0 | None
    writing: ContentWritingType0 | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.content_devices_item import ContentDevicesItem # noqa: PLC0415
        from ..models.content_keywords_type_0 import ContentKeywordsType0 # noqa: PLC0415
        from ..models.content_visitors_language_type_0 import ContentVisitorsLanguageType0 # noqa: PLC0415
        from ..models.content_writing_type_0 import ContentWritingType0 # noqa: PLC0415
        devices = []
        for devices_item_data in self.devices:
            devices_item = devices_item_data.to_dict()
            devices.append(devices_item)



        visitors_language: dict[str, Any] | None
        if isinstance(self.visitors_language, ContentVisitorsLanguageType0):
            visitors_language = self.visitors_language.to_dict()
        else:
            visitors_language = self.visitors_language

        keywords: dict[str, Any] | None
        if isinstance(self.keywords, ContentKeywordsType0):
            keywords = self.keywords.to_dict()
        else:
            keywords = self.keywords

        writing: dict[str, Any] | None
        if isinstance(self.writing, ContentWritingType0):
            writing = self.writing.to_dict()
        else:
            writing = self.writing


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "devices": devices,
            "visitors_language": visitors_language,
            "keywords": keywords,
            "writing": writing,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.content_devices_item import ContentDevicesItem # noqa: PLC0415
        from ..models.content_keywords_type_0 import ContentKeywordsType0 # noqa: PLC0415
        from ..models.content_visitors_language_type_0 import ContentVisitorsLanguageType0 # noqa: PLC0415
        from ..models.content_writing_type_0 import ContentWritingType0 # noqa: PLC0415
        d = dict(src_dict)
        devices = []
        _devices = d.pop("devices")
        for devices_item_data in (_devices):
            devices_item = ContentDevicesItem.from_dict(devices_item_data)



            devices.append(devices_item)


        def _parse_visitors_language(data: object) -> ContentVisitorsLanguageType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                visitors_language_type_0 = ContentVisitorsLanguageType0.from_dict(data)



                return visitors_language_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ContentVisitorsLanguageType0 | None, data)

        visitors_language = _parse_visitors_language(d.pop("visitors_language"))


        def _parse_keywords(data: object) -> ContentKeywordsType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                keywords_type_0 = ContentKeywordsType0.from_dict(data)



                return keywords_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ContentKeywordsType0 | None, data)

        keywords = _parse_keywords(d.pop("keywords"))


        def _parse_writing(data: object) -> ContentWritingType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                writing_type_0 = ContentWritingType0.from_dict(data)



                return writing_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ContentWritingType0 | None, data)

        writing = _parse_writing(d.pop("writing"))


        content = cls(
            devices=devices,
            visitors_language=visitors_language,
            keywords=keywords,
            writing=writing,
        )


        content.additional_properties = d
        return content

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
