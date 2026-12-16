from enum import StrEnum

class StoppedBy(StrEnum):
    CAPTCHA = "captcha"
    LOOK_ONLY = "look_only"
    STEP_LIMIT = "step_limit"
    TIME_LIMIT = "time_limit"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "StoppedBy":
        # The API may add a value later (its contract allows it): an unknown one is kept as a plain value.
        member = str.__new__(cls, str(value))
        member._name_ = str(value).upper()
        member._value_ = str(value)
        return member
