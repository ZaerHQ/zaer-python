from enum import StrEnum

class VisitorOutcome(StrEnum):
    GAVE_UP = "gave_up"
    REACHED = "reached"
    STOPPED = "stopped"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "VisitorOutcome":
        # The API may add a value later (its contract allows it): an unknown one is kept as a plain value.
        member = str.__new__(cls, str(value))
        member._name_ = str(value).upper()
        member._value_ = str(value)
        return member
