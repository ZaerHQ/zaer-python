from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.live_alert import LiveAlert





T = TypeVar("T", bound="LiveEventData")



@_attrs_define
class LiveEventData:
    """ 
        Attributes:
            site_id (str):
            alert (LiveAlert | None | Unset):
            issue_id (None | str | Unset):
            week (None | str | Unset):
     """

    site_id: str
    alert: LiveAlert | None | Unset = UNSET
    issue_id: None | str | Unset = UNSET
    week: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.live_alert import LiveAlert # noqa: PLC0415
        site_id = self.site_id

        alert: dict[str, Any] | None | Unset
        if isinstance(self.alert, Unset):
            alert = UNSET
        elif isinstance(self.alert, LiveAlert):
            alert = self.alert.to_dict()
        else:
            alert = self.alert

        issue_id: None | str | Unset
        if isinstance(self.issue_id, Unset):
            issue_id = UNSET
        else:
            issue_id = self.issue_id

        week: None | str | Unset
        if isinstance(self.week, Unset):
            week = UNSET
        else:
            week = self.week


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "site_id": site_id,
        })
        if alert is not UNSET:
            field_dict["alert"] = alert
        if issue_id is not UNSET:
            field_dict["issue_id"] = issue_id
        if week is not UNSET:
            field_dict["week"] = week

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.live_alert import LiveAlert # noqa: PLC0415
        d = dict(src_dict)
        site_id = d.pop("site_id")

        def _parse_alert(data: object) -> LiveAlert | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                alert_type_0 = LiveAlert.from_dict(data)



                return alert_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LiveAlert | None | Unset, data)

        alert = _parse_alert(d.pop("alert", UNSET))


        def _parse_issue_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        issue_id = _parse_issue_id(d.pop("issue_id", UNSET))


        def _parse_week(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        week = _parse_week(d.pop("week", UNSET))


        live_event_data = cls(
            site_id=site_id,
            alert=alert,
            issue_id=issue_id,
            week=week,
        )


        live_event_data.additional_properties = d
        return live_event_data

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
