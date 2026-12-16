from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="Limits")



@_attrs_define
class Limits:
    """ Every limit of the API, for the docs and the libraries. Calls are counted for each key and each connection.

        Attributes:
            picture_hosts (list[str]): The hosts every picture and upload link comes from, steady.
            reads_a_minute (int):
            writes_a_minute (int):
            starts_a_minute (int):
            calls_a_day (int):
            waits_at_once (int):
            longest_wait_s (int):
            drafts_open (int):
            drafts_a_day (int):
            draft_days (int):
            steps_a_call (int):
            list_most (int):
            exports_an_hour (int):
            pdfs_an_hour (int):
            uploads_an_hour (int):
            upload_max_bytes (int):
            upload_max_pixels (int):
            webhooks_a_team (int):
            default_cap_cents (int):
            picture_link_s (int):
            upload_link_s (int):
            access_token_s (int):
            currency (str):
     """

    picture_hosts: list[str]
    reads_a_minute: int
    writes_a_minute: int
    starts_a_minute: int
    calls_a_day: int
    waits_at_once: int
    longest_wait_s: int
    drafts_open: int
    drafts_a_day: int
    draft_days: int
    steps_a_call: int
    list_most: int
    exports_an_hour: int
    pdfs_an_hour: int
    uploads_an_hour: int
    upload_max_bytes: int
    upload_max_pixels: int
    webhooks_a_team: int
    default_cap_cents: int
    picture_link_s: int
    upload_link_s: int
    access_token_s: int
    currency: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        picture_hosts = self.picture_hosts



        reads_a_minute = self.reads_a_minute

        writes_a_minute = self.writes_a_minute

        starts_a_minute = self.starts_a_minute

        calls_a_day = self.calls_a_day

        waits_at_once = self.waits_at_once

        longest_wait_s = self.longest_wait_s

        drafts_open = self.drafts_open

        drafts_a_day = self.drafts_a_day

        draft_days = self.draft_days

        steps_a_call = self.steps_a_call

        list_most = self.list_most

        exports_an_hour = self.exports_an_hour

        pdfs_an_hour = self.pdfs_an_hour

        uploads_an_hour = self.uploads_an_hour

        upload_max_bytes = self.upload_max_bytes

        upload_max_pixels = self.upload_max_pixels

        webhooks_a_team = self.webhooks_a_team

        default_cap_cents = self.default_cap_cents

        picture_link_s = self.picture_link_s

        upload_link_s = self.upload_link_s

        access_token_s = self.access_token_s

        currency = self.currency


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "picture_hosts": picture_hosts,
            "reads_a_minute": reads_a_minute,
            "writes_a_minute": writes_a_minute,
            "starts_a_minute": starts_a_minute,
            "calls_a_day": calls_a_day,
            "waits_at_once": waits_at_once,
            "longest_wait_s": longest_wait_s,
            "drafts_open": drafts_open,
            "drafts_a_day": drafts_a_day,
            "draft_days": draft_days,
            "steps_a_call": steps_a_call,
            "list_most": list_most,
            "exports_an_hour": exports_an_hour,
            "pdfs_an_hour": pdfs_an_hour,
            "uploads_an_hour": uploads_an_hour,
            "upload_max_bytes": upload_max_bytes,
            "upload_max_pixels": upload_max_pixels,
            "webhooks_a_team": webhooks_a_team,
            "default_cap_cents": default_cap_cents,
            "picture_link_s": picture_link_s,
            "upload_link_s": upload_link_s,
            "access_token_s": access_token_s,
            "currency": currency,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        picture_hosts = cast(list[str], d.pop("picture_hosts"))


        reads_a_minute = d.pop("reads_a_minute")

        writes_a_minute = d.pop("writes_a_minute")

        starts_a_minute = d.pop("starts_a_minute")

        calls_a_day = d.pop("calls_a_day")

        waits_at_once = d.pop("waits_at_once")

        longest_wait_s = d.pop("longest_wait_s")

        drafts_open = d.pop("drafts_open")

        drafts_a_day = d.pop("drafts_a_day")

        draft_days = d.pop("draft_days")

        steps_a_call = d.pop("steps_a_call")

        list_most = d.pop("list_most")

        exports_an_hour = d.pop("exports_an_hour")

        pdfs_an_hour = d.pop("pdfs_an_hour")

        uploads_an_hour = d.pop("uploads_an_hour")

        upload_max_bytes = d.pop("upload_max_bytes")

        upload_max_pixels = d.pop("upload_max_pixels")

        webhooks_a_team = d.pop("webhooks_a_team")

        default_cap_cents = d.pop("default_cap_cents")

        picture_link_s = d.pop("picture_link_s")

        upload_link_s = d.pop("upload_link_s")

        access_token_s = d.pop("access_token_s")

        currency = d.pop("currency")

        limits = cls(
            picture_hosts=picture_hosts,
            reads_a_minute=reads_a_minute,
            writes_a_minute=writes_a_minute,
            starts_a_minute=starts_a_minute,
            calls_a_day=calls_a_day,
            waits_at_once=waits_at_once,
            longest_wait_s=longest_wait_s,
            drafts_open=drafts_open,
            drafts_a_day=drafts_a_day,
            draft_days=draft_days,
            steps_a_call=steps_a_call,
            list_most=list_most,
            exports_an_hour=exports_an_hour,
            pdfs_an_hour=pdfs_an_hour,
            uploads_an_hour=uploads_an_hour,
            upload_max_bytes=upload_max_bytes,
            upload_max_pixels=upload_max_pixels,
            webhooks_a_team=webhooks_a_team,
            default_cap_cents=default_cap_cents,
            picture_link_s=picture_link_s,
            upload_link_s=upload_link_s,
            access_token_s=access_token_s,
            currency=currency,
        )


        limits.additional_properties = d
        return limits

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
