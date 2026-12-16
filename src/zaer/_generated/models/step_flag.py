from enum import StrEnum

class StepFlag(StrEnum):
    APPROXIMATE = "approximate"
    BLANK = "blank"
    OFF_DOMAIN = "off_domain"
    RESCUED = "rescued"
    SETTLED_BY_TIMEOUT = "settled_by_timeout"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "StepFlag":
        # The API may add a value later (its contract allows it): an unknown one is kept as a plain value.
        member = str.__new__(cls, str(value))
        member._name_ = str(value).upper()
        member._value_ = str(value)
        return member
