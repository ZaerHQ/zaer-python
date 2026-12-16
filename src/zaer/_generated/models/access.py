from enum import StrEnum

class Access(StrEnum):
    FULL = "full"
    LOOK_ONLY = "look_only"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "Access":
        # The API may add a value later (its contract allows it): an unknown one is kept as a plain value.
        member = str.__new__(cls, str(value))
        member._name_ = str(value).upper()
        member._value_ = str(value)
        return member
