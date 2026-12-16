from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.locale import Locale
from ..models.share_audience import ShareAudience
from ..models.share_expiry import ShareExpiry
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ShareIn")



@_attrs_define
class ShareIn:
    """ `invited` can be set, but people are invited on zaer.ai only: no route takes an email address.

        Attributes:
            audience (ShareAudience): Who opens a share link.
            expiry (None | ShareExpiry | Unset):
            locale (Locale | None | Unset):
     """

    audience: ShareAudience
    expiry: None | ShareExpiry | Unset = UNSET
    locale: Locale | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        audience = self.audience.value

        expiry: None | str | Unset
        if isinstance(self.expiry, Unset):
            expiry = UNSET
        elif isinstance(self.expiry, ShareExpiry):
            expiry = self.expiry.value
        else:
            expiry = self.expiry

        locale: None | str | Unset
        if isinstance(self.locale, Unset):
            locale = UNSET
        elif isinstance(self.locale, Locale):
            locale = self.locale.value
        else:
            locale = self.locale


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "audience": audience,
        })
        if expiry is not UNSET:
            field_dict["expiry"] = expiry
        if locale is not UNSET:
            field_dict["locale"] = locale

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        audience = ShareAudience(d.pop("audience"))




        def _parse_expiry(data: object) -> None | ShareExpiry | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expiry_type_0 = ShareExpiry(data)



                return expiry_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ShareExpiry | Unset, data)

        expiry = _parse_expiry(d.pop("expiry", UNSET))


        def _parse_locale(data: object) -> Locale | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                locale_type_0 = Locale(data)



                return locale_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Locale | None | Unset, data)

        locale = _parse_locale(d.pop("locale", UNSET))


        share_in = cls(
            audience=audience,
            expiry=expiry,
            locale=locale,
        )


        share_in.additional_properties = d
        return share_in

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
