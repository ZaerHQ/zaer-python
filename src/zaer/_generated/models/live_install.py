from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="LiveInstall")



@_attrs_define
class LiveInstall:
    """ 
        Attributes:
            script_line (str):
            policy_lines (list[str]):
            private_page_rules (list[Any]):
            best_way (None | str):
            ways (list[Any]):
            prompt (str): The install in words, to paste to a developer or an AI tool.
     """

    script_line: str
    policy_lines: list[str]
    private_page_rules: list[Any]
    best_way: None | str
    ways: list[Any]
    prompt: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        script_line = self.script_line

        policy_lines = self.policy_lines



        private_page_rules = self.private_page_rules



        best_way: None | str
        best_way = self.best_way

        ways = self.ways



        prompt = self.prompt


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "script_line": script_line,
            "policy_lines": policy_lines,
            "private_page_rules": private_page_rules,
            "best_way": best_way,
            "ways": ways,
            "prompt": prompt,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        script_line = d.pop("script_line")

        policy_lines = cast(list[str], d.pop("policy_lines"))


        private_page_rules = cast(list[Any], d.pop("private_page_rules"))


        def _parse_best_way(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        best_way = _parse_best_way(d.pop("best_way"))


        ways = cast(list[Any], d.pop("ways"))


        prompt = d.pop("prompt")

        live_install = cls(
            script_line=script_line,
            policy_lines=policy_lines,
            private_page_rules=private_page_rules,
            best_way=best_way,
            ways=ways,
            prompt=prompt,
        )


        live_install.additional_properties = d
        return live_install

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
