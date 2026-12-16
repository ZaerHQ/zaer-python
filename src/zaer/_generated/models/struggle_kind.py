from enum import StrEnum

class StruggleKind(StrEnum):
    DISTRUST = "distrust"
    GAVE_UP = "gave_up"
    HESITATED = "hesitated"
    RETRIED = "retried"
    STUCK = "stuck"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "StruggleKind":
        # The API may add a value later (its contract allows it): an unknown one is kept as a plain value.
        member = str.__new__(cls, str(value))
        member._name_ = str(value).upper()
        member._value_ = str(value)
        return member
