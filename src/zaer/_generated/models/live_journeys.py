from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="LiveJourneys")



@_attrs_define
class LiveJourneys:
    """ 
        Attributes:
            goals (list[Any] | None):
            paths (list[Any] | None):
            groups (list[Any] | None):
            releases (list[Any] | None):
            compare (Any):
            forms (list[Any] | None):
     """

    goals: list[Any] | None
    paths: list[Any] | None
    groups: list[Any] | None
    releases: list[Any] | None
    compare: Any
    forms: list[Any] | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        goals: list[Any] | None
        if isinstance(self.goals, list):
            goals = self.goals


        else:
            goals = self.goals

        paths: list[Any] | None
        if isinstance(self.paths, list):
            paths = self.paths


        else:
            paths = self.paths

        groups: list[Any] | None
        if isinstance(self.groups, list):
            groups = self.groups


        else:
            groups = self.groups

        releases: list[Any] | None
        if isinstance(self.releases, list):
            releases = self.releases


        else:
            releases = self.releases

        compare = self.compare

        forms: list[Any] | None
        if isinstance(self.forms, list):
            forms = self.forms


        else:
            forms = self.forms


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "goals": goals,
            "paths": paths,
            "groups": groups,
            "releases": releases,
            "compare": compare,
            "forms": forms,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_goals(data: object) -> list[Any] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                goals_type_0 = cast(list[Any], data)

                return goals_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Any] | None, data)

        goals = _parse_goals(d.pop("goals"))


        def _parse_paths(data: object) -> list[Any] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                paths_type_0 = cast(list[Any], data)

                return paths_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Any] | None, data)

        paths = _parse_paths(d.pop("paths"))


        def _parse_groups(data: object) -> list[Any] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                groups_type_0 = cast(list[Any], data)

                return groups_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Any] | None, data)

        groups = _parse_groups(d.pop("groups"))


        def _parse_releases(data: object) -> list[Any] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                releases_type_0 = cast(list[Any], data)

                return releases_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Any] | None, data)

        releases = _parse_releases(d.pop("releases"))


        compare = d.pop("compare")

        def _parse_forms(data: object) -> list[Any] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                forms_type_0 = cast(list[Any], data)

                return forms_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Any] | None, data)

        forms = _parse_forms(d.pop("forms"))


        live_journeys = cls(
            goals=goals,
            paths=paths,
            groups=groups,
            releases=releases,
            compare=compare,
            forms=forms,
        )


        live_journeys.additional_properties = d
        return live_journeys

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
