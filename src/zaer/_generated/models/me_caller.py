from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.caller_kind import CallerKind
from ..models.permission import Permission
from ..models.start_place import StartPlace
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.caller_cap import CallerCap





T = TypeVar("T", bound="MeCaller")



@_attrs_define
class MeCaller:
    """ 
        Attributes:
            kind (CallerKind): Who calls the API: a person's key, or an app they connected.
            id (str): `key_...` or `con_...`
            name (str):
            permissions (list[Permission]):
            cap (CallerCap): The key's or connection's monthly cap: what its runs and checks were charged this UTC month,
                less returns.
            must_press_start (bool): "A person must press Start": a start answers 409 `person_must_start`.
            may_send_password (bool): False: a test account's password is typed on zaer.ai, never sent.
            own_button (bool):
            starts (StartPlace): Where a caller's runs and checks start.
            last_used_at (datetime.datetime | None):
     """

    kind: CallerKind
    id: str
    name: str
    permissions: list[Permission]
    cap: CallerCap
    must_press_start: bool
    may_send_password: bool
    own_button: bool
    starts: StartPlace
    last_used_at: datetime.datetime | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.caller_cap import CallerCap # noqa: PLC0415
        kind = self.kind.value

        id = self.id

        name = self.name

        permissions = []
        for permissions_item_data in self.permissions:
            permissions_item = permissions_item_data.value
            permissions.append(permissions_item)



        cap = self.cap.to_dict()

        must_press_start = self.must_press_start

        may_send_password = self.may_send_password

        own_button = self.own_button

        starts = self.starts.value

        last_used_at: None | str
        if isinstance(self.last_used_at, datetime.datetime):
            last_used_at = self.last_used_at.isoformat()
        else:
            last_used_at = self.last_used_at


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "kind": kind,
            "id": id,
            "name": name,
            "permissions": permissions,
            "cap": cap,
            "must_press_start": must_press_start,
            "may_send_password": may_send_password,
            "own_button": own_button,
            "starts": starts,
            "last_used_at": last_used_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.caller_cap import CallerCap # noqa: PLC0415
        d = dict(src_dict)
        kind = CallerKind(d.pop("kind"))




        id = d.pop("id")

        name = d.pop("name")

        permissions = []
        _permissions = d.pop("permissions")
        for permissions_item_data in (_permissions):
            permissions_item = Permission(permissions_item_data)



            permissions.append(permissions_item)


        cap = CallerCap.from_dict(d.pop("cap"))




        must_press_start = d.pop("must_press_start")

        may_send_password = d.pop("may_send_password")

        own_button = d.pop("own_button")

        starts = StartPlace(d.pop("starts"))




        def _parse_last_used_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_used_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_used_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_used_at = _parse_last_used_at(d.pop("last_used_at"))


        me_caller = cls(
            kind=kind,
            id=id,
            name=name,
            permissions=permissions,
            cap=cap,
            must_press_start=must_press_start,
            may_send_password=may_send_password,
            own_button=own_button,
            starts=starts,
            last_used_at=last_used_at,
        )


        me_caller.additional_properties = d
        return me_caller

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
