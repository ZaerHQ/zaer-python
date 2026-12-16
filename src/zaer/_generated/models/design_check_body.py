from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.design_link_body import DesignLinkBody
  from ..models.design_screen_body import DesignScreenBody
  from ..models.not_simulated_body import NotSimulatedBody
  from ..models.visitor_setup_body import VisitorSetupBody





T = TypeVar("T", bound="DesignCheckBody")



@_attrs_define
class DesignCheckBody:
    """ 
        Attributes:
            name (str):
            goal (str):
            screens (list[DesignScreenBody]):
            max_price_cents (int): The most you agree to pay. Under the real price: 409.
            start (None | str | Unset): The first screen's id. Left out: the first.
            links (list[DesignLinkBody] | Unset):
            not_simulated (list[NotSimulatedBody] | Unset):
            visitors (VisitorSetupBody | Unset):
            person_pressed (bool | Unset): Ignored unless the call comes through Zaer's MCP. Default: False.
     """

    name: str
    goal: str
    screens: list[DesignScreenBody]
    max_price_cents: int
    start: None | str | Unset = UNSET
    links: list[DesignLinkBody] | Unset = UNSET
    not_simulated: list[NotSimulatedBody] | Unset = UNSET
    visitors: VisitorSetupBody | Unset = UNSET
    person_pressed: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.design_link_body import DesignLinkBody # noqa: PLC0415
        from ..models.design_screen_body import DesignScreenBody # noqa: PLC0415
        from ..models.not_simulated_body import NotSimulatedBody # noqa: PLC0415
        from ..models.visitor_setup_body import VisitorSetupBody # noqa: PLC0415
        name = self.name

        goal = self.goal

        screens = []
        for screens_item_data in self.screens:
            screens_item = screens_item_data.to_dict()
            screens.append(screens_item)



        max_price_cents = self.max_price_cents

        start: None | str | Unset
        if isinstance(self.start, Unset):
            start = UNSET
        else:
            start = self.start

        links: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.links, Unset):
            links = []
            for links_item_data in self.links:
                links_item = links_item_data.to_dict()
                links.append(links_item)



        not_simulated: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.not_simulated, Unset):
            not_simulated = []
            for not_simulated_item_data in self.not_simulated:
                not_simulated_item = not_simulated_item_data.to_dict()
                not_simulated.append(not_simulated_item)



        visitors: dict[str, Any] | Unset = UNSET
        if not isinstance(self.visitors, Unset):
            visitors = self.visitors.to_dict()

        person_pressed = self.person_pressed


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "name": name,
            "goal": goal,
            "screens": screens,
            "max_price_cents": max_price_cents,
        })
        if start is not UNSET:
            field_dict["start"] = start
        if links is not UNSET:
            field_dict["links"] = links
        if not_simulated is not UNSET:
            field_dict["not_simulated"] = not_simulated
        if visitors is not UNSET:
            field_dict["visitors"] = visitors
        if person_pressed is not UNSET:
            field_dict["person_pressed"] = person_pressed

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.design_link_body import DesignLinkBody # noqa: PLC0415
        from ..models.design_screen_body import DesignScreenBody # noqa: PLC0415
        from ..models.not_simulated_body import NotSimulatedBody # noqa: PLC0415
        from ..models.visitor_setup_body import VisitorSetupBody # noqa: PLC0415
        d = dict(src_dict)
        name = d.pop("name")

        goal = d.pop("goal")

        screens = []
        _screens = d.pop("screens")
        for screens_item_data in (_screens):
            screens_item = DesignScreenBody.from_dict(screens_item_data)



            screens.append(screens_item)


        max_price_cents = d.pop("max_price_cents")

        def _parse_start(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        start = _parse_start(d.pop("start", UNSET))


        _links = d.pop("links", UNSET)
        links: list[DesignLinkBody] | Unset = UNSET
        if _links is not UNSET:
            links = []
            for links_item_data in _links:
                links_item = DesignLinkBody.from_dict(links_item_data)



                links.append(links_item)


        _not_simulated = d.pop("not_simulated", UNSET)
        not_simulated: list[NotSimulatedBody] | Unset = UNSET
        if _not_simulated is not UNSET:
            not_simulated = []
            for not_simulated_item_data in _not_simulated:
                not_simulated_item = NotSimulatedBody.from_dict(not_simulated_item_data)



                not_simulated.append(not_simulated_item)


        _visitors = d.pop("visitors", UNSET)
        visitors: VisitorSetupBody | Unset
        if isinstance(_visitors,  Unset):
            visitors = UNSET
        else:
            visitors = VisitorSetupBody.from_dict(_visitors)




        person_pressed = d.pop("person_pressed", UNSET)

        design_check_body = cls(
            name=name,
            goal=goal,
            screens=screens,
            max_price_cents=max_price_cents,
            start=start,
            links=links,
            not_simulated=not_simulated,
            visitors=visitors,
            person_pressed=person_pressed,
        )


        design_check_body.additional_properties = d
        return design_check_body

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
