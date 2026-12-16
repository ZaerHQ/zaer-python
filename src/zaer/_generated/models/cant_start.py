from enum import StrEnum

class CantStart(StrEnum):
    BALANCE_SHORT = "balance_short"
    CAP_REACHED = "cap_reached"
    EXPIRED = "expired"
    GOAL_MISSING = "goal_missing"
    PASSWORD_MISSING = "password_missing"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "CantStart":
        # The API may add a value later (its contract allows it): an unknown one is kept as a plain value.
        member = str.__new__(cls, str(value))
        member._name_ = str(value).upper()
        member._value_ = str(value)
        return member
