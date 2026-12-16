from enum import StrEnum

class IssueStatus(StrEnum):
    IGNORED = "ignored"
    OPEN = "open"
    PARTLY_RESOLVED = "partly_resolved"
    RESOLVED = "resolved"
    WONT_FIX = "wont_fix"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "IssueStatus":
        # The API may add a value later (its contract allows it): an unknown one is kept as a plain value.
        member = str.__new__(cls, str(value))
        member._name_ = str(value).upper()
        member._value_ = str(value)
        return member
