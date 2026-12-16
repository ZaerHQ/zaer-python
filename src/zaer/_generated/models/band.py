from enum import StrEnum

class Band(StrEnum):
    GOOD = "good"
    NEEDS_WORK = "needs_work"
    POOR = "poor"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "Band":
        # The API may add a value later (its contract allows it): an unknown one is kept as a plain value.
        member = str.__new__(cls, str(value))
        member._name_ = str(value).upper()
        member._value_ = str(value)
        return member
