from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.features import Features
  from ..models.me_balance import MeBalance
  from ..models.me_caller import MeCaller
  from ..models.me_person import MePerson
  from ..models.me_team import MeTeam
  from ..models.team_spending import TeamSpending





T = TypeVar("T", bound="Me")



@_attrs_define
class Me:
    """ 
        Attributes:
            person (MePerson):
            team (MeTeam | None):
            caller (MeCaller):
            balance (MeBalance):
            team_spending (TeamSpending):
            features (Features): The parts of the API switched on here. A part that is off answers 404.
     """

    person: MePerson
    team: MeTeam | None
    caller: MeCaller
    balance: MeBalance
    team_spending: TeamSpending
    features: Features
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.features import Features # noqa: PLC0415
        from ..models.me_balance import MeBalance # noqa: PLC0415
        from ..models.me_caller import MeCaller # noqa: PLC0415
        from ..models.me_person import MePerson # noqa: PLC0415
        from ..models.me_team import MeTeam # noqa: PLC0415
        from ..models.team_spending import TeamSpending # noqa: PLC0415
        person = self.person.to_dict()

        team: dict[str, Any] | None
        if isinstance(self.team, MeTeam):
            team = self.team.to_dict()
        else:
            team = self.team

        caller = self.caller.to_dict()

        balance = self.balance.to_dict()

        team_spending = self.team_spending.to_dict()

        features = self.features.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "person": person,
            "team": team,
            "caller": caller,
            "balance": balance,
            "team_spending": team_spending,
            "features": features,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.features import Features # noqa: PLC0415
        from ..models.me_balance import MeBalance # noqa: PLC0415
        from ..models.me_caller import MeCaller # noqa: PLC0415
        from ..models.me_person import MePerson # noqa: PLC0415
        from ..models.me_team import MeTeam # noqa: PLC0415
        from ..models.team_spending import TeamSpending # noqa: PLC0415
        d = dict(src_dict)
        person = MePerson.from_dict(d.pop("person"))




        def _parse_team(data: object) -> MeTeam | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                team_type_0 = MeTeam.from_dict(data)



                return team_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MeTeam | None, data)

        team = _parse_team(d.pop("team"))


        caller = MeCaller.from_dict(d.pop("caller"))




        balance = MeBalance.from_dict(d.pop("balance"))




        team_spending = TeamSpending.from_dict(d.pop("team_spending"))




        features = Features.from_dict(d.pop("features"))




        me = cls(
            person=person,
            team=team,
            caller=caller,
            balance=balance,
            team_spending=team_spending,
            features=features,
        )


        me.additional_properties = d
        return me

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
