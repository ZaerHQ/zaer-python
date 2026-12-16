from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.design_prices import DesignPrices
  from ..models.live_pro_price import LiveProPrice





T = TypeVar("T", bound="Prices")



@_attrs_define
class Prices:
    """ A run of N visitors costs `run_cents + N * visitor_cents`. A part that is off is null.

        Attributes:
            currency (str):
            run_cents (int):
            visitor_cents (int):
            min_visitors (int):
            max_visitors (int):
            sizes (list[int]):
            pick (int):
            picture_check_cents (int | None):
            design (DesignPrices | None):
            live_pro (list[LiveProPrice] | None):
     """

    currency: str
    run_cents: int
    visitor_cents: int
    min_visitors: int
    max_visitors: int
    sizes: list[int]
    pick: int
    picture_check_cents: int | None
    design: DesignPrices | None
    live_pro: list[LiveProPrice] | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.design_prices import DesignPrices # noqa: PLC0415
        from ..models.live_pro_price import LiveProPrice # noqa: PLC0415
        currency = self.currency

        run_cents = self.run_cents

        visitor_cents = self.visitor_cents

        min_visitors = self.min_visitors

        max_visitors = self.max_visitors

        sizes = self.sizes



        pick = self.pick

        picture_check_cents: int | None
        picture_check_cents = self.picture_check_cents

        design: dict[str, Any] | None
        if isinstance(self.design, DesignPrices):
            design = self.design.to_dict()
        else:
            design = self.design

        live_pro: list[dict[str, Any]] | None
        if isinstance(self.live_pro, list):
            live_pro = []
            for live_pro_type_0_item_data in self.live_pro:
                live_pro_type_0_item = live_pro_type_0_item_data.to_dict()
                live_pro.append(live_pro_type_0_item)


        else:
            live_pro = self.live_pro


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "currency": currency,
            "run_cents": run_cents,
            "visitor_cents": visitor_cents,
            "min_visitors": min_visitors,
            "max_visitors": max_visitors,
            "sizes": sizes,
            "pick": pick,
            "picture_check_cents": picture_check_cents,
            "design": design,
            "live_pro": live_pro,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.design_prices import DesignPrices # noqa: PLC0415
        from ..models.live_pro_price import LiveProPrice # noqa: PLC0415
        d = dict(src_dict)
        currency = d.pop("currency")

        run_cents = d.pop("run_cents")

        visitor_cents = d.pop("visitor_cents")

        min_visitors = d.pop("min_visitors")

        max_visitors = d.pop("max_visitors")

        sizes = cast(list[int], d.pop("sizes"))


        pick = d.pop("pick")

        def _parse_picture_check_cents(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        picture_check_cents = _parse_picture_check_cents(d.pop("picture_check_cents"))


        def _parse_design(data: object) -> DesignPrices | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                design_type_0 = DesignPrices.from_dict(data)



                return design_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DesignPrices | None, data)

        design = _parse_design(d.pop("design"))


        def _parse_live_pro(data: object) -> list[LiveProPrice] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                live_pro_type_0 = []
                _live_pro_type_0 = data
                for live_pro_type_0_item_data in (_live_pro_type_0):
                    live_pro_type_0_item = LiveProPrice.from_dict(live_pro_type_0_item_data)



                    live_pro_type_0.append(live_pro_type_0_item)

                return live_pro_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[LiveProPrice] | None, data)

        live_pro = _parse_live_pro(d.pop("live_pro"))


        prices = cls(
            currency=currency,
            run_cents=run_cents,
            visitor_cents=visitor_cents,
            min_visitors=min_visitors,
            max_visitors=max_visitors,
            sizes=sizes,
            pick=pick,
            picture_check_cents=picture_check_cents,
            design=design,
            live_pro=live_pro,
        )


        prices.additional_properties = d
        return prices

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
