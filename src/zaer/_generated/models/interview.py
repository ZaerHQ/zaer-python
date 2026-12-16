from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.answer import Answer
  from ..models.interview_problem import InterviewProblem





T = TypeVar("T", bound="Interview")



@_attrs_define
class Interview:
    """ 
        Attributes:
            language (str):
            three_words (list[str]):
            three_words_original (list[str] | None):
            impressions (Answer | None):
            expected (Answer | None):
            nearly_left (Answer | None):
            change_first (Answer | None):
            problems (list[InterviewProblem]):
            quotes (list[Answer]):
     """

    language: str
    three_words: list[str]
    three_words_original: list[str] | None
    impressions: Answer | None
    expected: Answer | None
    nearly_left: Answer | None
    change_first: Answer | None
    problems: list[InterviewProblem]
    quotes: list[Answer]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.answer import Answer # noqa: PLC0415
        from ..models.interview_problem import InterviewProblem # noqa: PLC0415
        language = self.language

        three_words = self.three_words



        three_words_original: list[str] | None
        if isinstance(self.three_words_original, list):
            three_words_original = self.three_words_original


        else:
            three_words_original = self.three_words_original

        impressions: dict[str, Any] | None
        if isinstance(self.impressions, Answer):
            impressions = self.impressions.to_dict()
        else:
            impressions = self.impressions

        expected: dict[str, Any] | None
        if isinstance(self.expected, Answer):
            expected = self.expected.to_dict()
        else:
            expected = self.expected

        nearly_left: dict[str, Any] | None
        if isinstance(self.nearly_left, Answer):
            nearly_left = self.nearly_left.to_dict()
        else:
            nearly_left = self.nearly_left

        change_first: dict[str, Any] | None
        if isinstance(self.change_first, Answer):
            change_first = self.change_first.to_dict()
        else:
            change_first = self.change_first

        problems = []
        for problems_item_data in self.problems:
            problems_item = problems_item_data.to_dict()
            problems.append(problems_item)



        quotes = []
        for quotes_item_data in self.quotes:
            quotes_item = quotes_item_data.to_dict()
            quotes.append(quotes_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "language": language,
            "three_words": three_words,
            "three_words_original": three_words_original,
            "impressions": impressions,
            "expected": expected,
            "nearly_left": nearly_left,
            "change_first": change_first,
            "problems": problems,
            "quotes": quotes,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.answer import Answer # noqa: PLC0415
        from ..models.interview_problem import InterviewProblem # noqa: PLC0415
        d = dict(src_dict)
        language = d.pop("language")

        three_words = cast(list[str], d.pop("three_words"))


        def _parse_three_words_original(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                three_words_original_type_0 = cast(list[str], data)

                return three_words_original_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        three_words_original = _parse_three_words_original(d.pop("three_words_original"))


        def _parse_impressions(data: object) -> Answer | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                impressions_type_0 = Answer.from_dict(data)



                return impressions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Answer | None, data)

        impressions = _parse_impressions(d.pop("impressions"))


        def _parse_expected(data: object) -> Answer | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                expected_type_0 = Answer.from_dict(data)



                return expected_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Answer | None, data)

        expected = _parse_expected(d.pop("expected"))


        def _parse_nearly_left(data: object) -> Answer | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                nearly_left_type_0 = Answer.from_dict(data)



                return nearly_left_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Answer | None, data)

        nearly_left = _parse_nearly_left(d.pop("nearly_left"))


        def _parse_change_first(data: object) -> Answer | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                change_first_type_0 = Answer.from_dict(data)



                return change_first_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Answer | None, data)

        change_first = _parse_change_first(d.pop("change_first"))


        problems = []
        _problems = d.pop("problems")
        for problems_item_data in (_problems):
            problems_item = InterviewProblem.from_dict(problems_item_data)



            problems.append(problems_item)


        quotes = []
        _quotes = d.pop("quotes")
        for quotes_item_data in (_quotes):
            quotes_item = Answer.from_dict(quotes_item_data)



            quotes.append(quotes_item)


        interview = cls(
            language=language,
            three_words=three_words,
            three_words_original=three_words_original,
            impressions=impressions,
            expected=expected,
            nearly_left=nearly_left,
            change_first=change_first,
            problems=problems,
            quotes=quotes,
        )


        interview.additional_properties = d
        return interview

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
