from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.live_plan import LivePlan
from typing import cast
import datetime






T = TypeVar("T", bound="LiveSite")



@_attrs_define
class LiveSite:
    """ 
        Attributes:
            id (str): `site_...`, or `example`.
            name (str):
            address (str):
            host (str):
            plan (LivePlan): A Zaer Live site's plan.
            connected (bool): The script has sent its first visit.
            paused (bool):
            first_visitor_at (datetime.datetime | None):
            created_at (datetime.datetime | None):
     """

    id: str
    name: str
    address: str
    host: str
    plan: LivePlan
    connected: bool
    paused: bool
    first_visitor_at: datetime.datetime | None
    created_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        address = self.address

        host = self.host

        plan = self.plan.value

        connected = self.connected

        paused = self.paused

        first_visitor_at: None | str
        if isinstance(self.first_visitor_at, datetime.datetime):
            first_visitor_at = self.first_visitor_at.isoformat()
        else:
            first_visitor_at = self.first_visitor_at

        created_at: None | str
        if isinstance(self.created_at, datetime.datetime):
            created_at = self.created_at.isoformat()
        else:
            created_at = self.created_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "name": name,
            "address": address,
            "host": host,
            "plan": plan,
            "connected": connected,
            "paused": paused,
            "first_visitor_at": first_visitor_at,
            "created_at": created_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        address = d.pop("address")

        host = d.pop("host")

        plan = LivePlan(d.pop("plan"))




        connected = d.pop("connected")

        paused = d.pop("paused")

        def _parse_first_visitor_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                first_visitor_at_type_0 = datetime.datetime.fromisoformat(data)



                return first_visitor_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        first_visitor_at = _parse_first_visitor_at(d.pop("first_visitor_at"))


        def _parse_created_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_at_type_0 = datetime.datetime.fromisoformat(data)



                return created_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        created_at = _parse_created_at(d.pop("created_at"))


        live_site = cls(
            id=id,
            name=name,
            address=address,
            host=host,
            plan=plan,
            connected=connected,
            paused=paused,
            first_visitor_at=first_visitor_at,
            created_at=created_at,
        )


        live_site.additional_properties = d
        return live_site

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
