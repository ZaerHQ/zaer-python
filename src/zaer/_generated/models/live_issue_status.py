from enum import StrEnum

class LiveIssueStatus(StrEnum):
    GONE = "gone"
    NEW = "new"
    STILL_THERE = "still_there"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "LiveIssueStatus":
        # The API may add a value later (its contract allows it): an unknown one is kept as a plain value.
        member = str.__new__(cls, str(value))
        member._name_ = str(value).upper()
        member._value_ = str(value)
        return member
