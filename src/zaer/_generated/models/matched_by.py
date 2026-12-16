from enum import StrEnum

class MatchedBy(StrEnum):
    PAGE_AND_KIND = "page_and_kind"
    PAGE_ONLY = "page_only"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "MatchedBy":
        # The API may add a value later (its contract allows it): an unknown one is kept as a plain value.
        member = str.__new__(cls, str(value))
        member._name_ = str(value).upper()
        member._value_ = str(value)
        return member
