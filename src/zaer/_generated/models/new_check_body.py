from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.map_ import Map
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.check_context import CheckContext
  from ..models.element import Element
  from ..models.picture_source import PictureSource





T = TypeVar("T", bound="NewCheckBody")



@_attrs_define
class NewCheckBody:
    """ 
        Attributes:
            picture (PictureSource): One of: an upload of yours, or a public picture address (fetched by Zaer). No design-
                tool links.
            goal (None | str | Unset):
            context (CheckContext | None | Unset):
            elements (list[Element] | None | Unset):
            maps (list[Map] | None | Unset): Which maps to answer. Zaer always makes them all.
            max_price_cents (int | None | Unset): Needed while the price is above 0.
            person_pressed (bool | Unset): Ignored unless the call comes through Zaer's MCP. Default: False.
     """

    picture: PictureSource
    goal: None | str | Unset = UNSET
    context: CheckContext | None | Unset = UNSET
    elements: list[Element] | None | Unset = UNSET
    maps: list[Map] | None | Unset = UNSET
    max_price_cents: int | None | Unset = UNSET
    person_pressed: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.check_context import CheckContext # noqa: PLC0415
        from ..models.element import Element # noqa: PLC0415
        from ..models.picture_source import PictureSource # noqa: PLC0415
        picture = self.picture.to_dict()

        goal: None | str | Unset
        if isinstance(self.goal, Unset):
            goal = UNSET
        else:
            goal = self.goal

        context: dict[str, Any] | None | Unset
        if isinstance(self.context, Unset):
            context = UNSET
        elif isinstance(self.context, CheckContext):
            context = self.context.to_dict()
        else:
            context = self.context

        elements: list[dict[str, Any]] | None | Unset
        if isinstance(self.elements, Unset):
            elements = UNSET
        elif isinstance(self.elements, list):
            elements = []
            for elements_type_0_item_data in self.elements:
                elements_type_0_item = elements_type_0_item_data.to_dict()
                elements.append(elements_type_0_item)


        else:
            elements = self.elements

        maps: list[str] | None | Unset
        if isinstance(self.maps, Unset):
            maps = UNSET
        elif isinstance(self.maps, list):
            maps = []
            for maps_type_0_item_data in self.maps:
                maps_type_0_item = maps_type_0_item_data.value
                maps.append(maps_type_0_item)


        else:
            maps = self.maps

        max_price_cents: int | None | Unset
        if isinstance(self.max_price_cents, Unset):
            max_price_cents = UNSET
        else:
            max_price_cents = self.max_price_cents

        person_pressed = self.person_pressed


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "picture": picture,
        })
        if goal is not UNSET:
            field_dict["goal"] = goal
        if context is not UNSET:
            field_dict["context"] = context
        if elements is not UNSET:
            field_dict["elements"] = elements
        if maps is not UNSET:
            field_dict["maps"] = maps
        if max_price_cents is not UNSET:
            field_dict["max_price_cents"] = max_price_cents
        if person_pressed is not UNSET:
            field_dict["person_pressed"] = person_pressed

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.check_context import CheckContext # noqa: PLC0415
        from ..models.element import Element # noqa: PLC0415
        from ..models.picture_source import PictureSource # noqa: PLC0415
        d = dict(src_dict)
        picture = PictureSource.from_dict(d.pop("picture"))




        def _parse_goal(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        goal = _parse_goal(d.pop("goal", UNSET))


        def _parse_context(data: object) -> CheckContext | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                context_type_0 = CheckContext.from_dict(data)



                return context_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CheckContext | None | Unset, data)

        context = _parse_context(d.pop("context", UNSET))


        def _parse_elements(data: object) -> list[Element] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                elements_type_0 = []
                _elements_type_0 = data
                for elements_type_0_item_data in (_elements_type_0):
                    elements_type_0_item = Element.from_dict(elements_type_0_item_data)



                    elements_type_0.append(elements_type_0_item)

                return elements_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Element] | None | Unset, data)

        elements = _parse_elements(d.pop("elements", UNSET))


        def _parse_maps(data: object) -> list[Map] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                maps_type_0 = []
                _maps_type_0 = data
                for maps_type_0_item_data in (_maps_type_0):
                    maps_type_0_item = Map(maps_type_0_item_data)



                    maps_type_0.append(maps_type_0_item)

                return maps_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Map] | None | Unset, data)

        maps = _parse_maps(d.pop("maps", UNSET))


        def _parse_max_price_cents(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_price_cents = _parse_max_price_cents(d.pop("max_price_cents", UNSET))


        person_pressed = d.pop("person_pressed", UNSET)

        new_check_body = cls(
            picture=picture,
            goal=goal,
            context=context,
            elements=elements,
            maps=maps,
            max_price_cents=max_price_cents,
            person_pressed=person_pressed,
        )


        new_check_body.additional_properties = d
        return new_check_body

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
