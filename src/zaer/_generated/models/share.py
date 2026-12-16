from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.locale import Locale
from ..models.share_audience import ShareAudience
from typing import cast
import datetime






T = TypeVar("T", bound="Share")



@_attrs_define
class Share:
    """ 
        Attributes:
            url (str):
            audience (ShareAudience): Who opens a share link.
            invited (int): How many people are invited (on zaer.ai).
            expires_at (datetime.datetime | None):
            expired (bool):
            locale (Locale | None):
            created_at (datetime.datetime):
     """

    url: str
    audience: ShareAudience
    invited: int
    expires_at: datetime.datetime | None
    expired: bool
    locale: Locale | None
    created_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        url = self.url

        audience = self.audience.value

        invited = self.invited

        expires_at: None | str
        if isinstance(self.expires_at, datetime.datetime):
            expires_at = self.expires_at.isoformat()
        else:
            expires_at = self.expires_at

        expired = self.expired

        locale: None | str
        if isinstance(self.locale, Locale):
            locale = self.locale.value
        else:
            locale = self.locale

        created_at = self.created_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "url": url,
            "audience": audience,
            "invited": invited,
            "expires_at": expires_at,
            "expired": expired,
            "locale": locale,
            "created_at": created_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        url = d.pop("url")

        audience = ShareAudience(d.pop("audience"))




        invited = d.pop("invited")

        def _parse_expires_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expires_at_type_0 = datetime.datetime.fromisoformat(data)



                return expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        expires_at = _parse_expires_at(d.pop("expires_at"))


        expired = d.pop("expired")

        def _parse_locale(data: object) -> Locale | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                locale_type_0 = Locale(data)



                return locale_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Locale | None, data)

        locale = _parse_locale(d.pop("locale"))


        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))




        share = cls(
            url=url,
            audience=audience,
            invited=invited,
            expires_at=expires_at,
            expired=expired,
            locale=locale,
            created_at=created_at,
        )


        share.additional_properties = d
        return share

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
