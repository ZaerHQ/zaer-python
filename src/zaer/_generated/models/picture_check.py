from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.check_failure import CheckFailure
from ..models.check_state import CheckState
from ..models.elements_from import ElementsFrom
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.issue import Issue
  from ..models.look import Look
  from ..models.map_result import MapResult
  from ..models.picture import Picture
  from ..models.picture_compared import PictureCompared
  from ..models.picture_notice import PictureNotice
  from ..models.price import Price





T = TypeVar("T", bound="PictureCheck")



@_attrs_define
class PictureCheck:
    """ A picture check. `note`: a fixed line on how far to trust it; show it unchanged.

        Attributes:
            id (str): `chk_...`
            state (CheckState): `pending` while it is being made, then `ready` or `failed`.
            failure (CheckFailure | None):
            picture (None | Picture):
            goal (None | str):
            elements_from (ElementsFrom):
            maps (list[MapResult]):
            first_looks (list[Look]):
            compared (None | PictureCompared):
            notices (list[PictureNotice]):
            price (Price):
            created_at (datetime.datetime):
            finished_at (datetime.datetime | None):
            note (str):
            issues (list[Issue]): The expert review's, without the measured check and the fix code.
     """

    id: str
    state: CheckState
    failure: CheckFailure | None
    picture: None | Picture
    goal: None | str
    elements_from: ElementsFrom
    maps: list[MapResult]
    first_looks: list[Look]
    compared: None | PictureCompared
    notices: list[PictureNotice]
    price: Price
    created_at: datetime.datetime
    finished_at: datetime.datetime | None
    note: str
    issues: list[Issue]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.issue import Issue # noqa: PLC0415
        from ..models.look import Look # noqa: PLC0415
        from ..models.map_result import MapResult # noqa: PLC0415
        from ..models.picture import Picture # noqa: PLC0415
        from ..models.picture_compared import PictureCompared # noqa: PLC0415
        from ..models.picture_notice import PictureNotice # noqa: PLC0415
        from ..models.price import Price # noqa: PLC0415
        id = self.id

        state = self.state.value

        failure: None | str
        if isinstance(self.failure, CheckFailure):
            failure = self.failure.value
        else:
            failure = self.failure

        picture: dict[str, Any] | None
        if isinstance(self.picture, Picture):
            picture = self.picture.to_dict()
        else:
            picture = self.picture

        goal: None | str
        goal = self.goal

        elements_from = self.elements_from.value

        maps = []
        for maps_item_data in self.maps:
            maps_item = maps_item_data.to_dict()
            maps.append(maps_item)



        first_looks = []
        for first_looks_item_data in self.first_looks:
            first_looks_item = first_looks_item_data.to_dict()
            first_looks.append(first_looks_item)



        compared: dict[str, Any] | None
        if isinstance(self.compared, PictureCompared):
            compared = self.compared.to_dict()
        else:
            compared = self.compared

        notices = []
        for notices_item_data in self.notices:
            notices_item = notices_item_data.to_dict()
            notices.append(notices_item)



        price = self.price.to_dict()

        created_at = self.created_at.isoformat()

        finished_at: None | str
        if isinstance(self.finished_at, datetime.datetime):
            finished_at = self.finished_at.isoformat()
        else:
            finished_at = self.finished_at

        note = self.note

        issues = []
        for issues_item_data in self.issues:
            issues_item = issues_item_data.to_dict()
            issues.append(issues_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "state": state,
            "failure": failure,
            "picture": picture,
            "goal": goal,
            "elements_from": elements_from,
            "maps": maps,
            "first_looks": first_looks,
            "compared": compared,
            "notices": notices,
            "price": price,
            "created_at": created_at,
            "finished_at": finished_at,
            "note": note,
            "issues": issues,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.issue import Issue # noqa: PLC0415
        from ..models.look import Look # noqa: PLC0415
        from ..models.map_result import MapResult # noqa: PLC0415
        from ..models.picture import Picture # noqa: PLC0415
        from ..models.picture_compared import PictureCompared # noqa: PLC0415
        from ..models.picture_notice import PictureNotice # noqa: PLC0415
        from ..models.price import Price # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id")

        state = CheckState(d.pop("state"))




        def _parse_failure(data: object) -> CheckFailure | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                failure_type_0 = CheckFailure(data)



                return failure_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CheckFailure | None, data)

        failure = _parse_failure(d.pop("failure"))


        def _parse_picture(data: object) -> None | Picture:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                picture_type_0 = Picture.from_dict(data)



                return picture_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Picture, data)

        picture = _parse_picture(d.pop("picture"))


        def _parse_goal(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        goal = _parse_goal(d.pop("goal"))


        elements_from = ElementsFrom(d.pop("elements_from"))




        maps = []
        _maps = d.pop("maps")
        for maps_item_data in (_maps):
            maps_item = MapResult.from_dict(maps_item_data)



            maps.append(maps_item)


        first_looks = []
        _first_looks = d.pop("first_looks")
        for first_looks_item_data in (_first_looks):
            first_looks_item = Look.from_dict(first_looks_item_data)



            first_looks.append(first_looks_item)


        def _parse_compared(data: object) -> None | PictureCompared:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                compared_type_0 = PictureCompared.from_dict(data)



                return compared_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PictureCompared, data)

        compared = _parse_compared(d.pop("compared"))


        notices = []
        _notices = d.pop("notices")
        for notices_item_data in (_notices):
            notices_item = PictureNotice.from_dict(notices_item_data)



            notices.append(notices_item)


        price = Price.from_dict(d.pop("price"))




        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))




        def _parse_finished_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                finished_at_type_0 = datetime.datetime.fromisoformat(data)



                return finished_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        finished_at = _parse_finished_at(d.pop("finished_at"))


        note = d.pop("note")

        issues = []
        _issues = d.pop("issues")
        for issues_item_data in (_issues):
            issues_item = Issue.from_dict(issues_item_data)



            issues.append(issues_item)


        picture_check = cls(
            id=id,
            state=state,
            failure=failure,
            picture=picture,
            goal=goal,
            elements_from=elements_from,
            maps=maps,
            first_looks=first_looks,
            compared=compared,
            notices=notices,
            price=price,
            created_at=created_at,
            finished_at=finished_at,
            note=note,
            issues=issues,
        )


        picture_check.additional_properties = d
        return picture_check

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
