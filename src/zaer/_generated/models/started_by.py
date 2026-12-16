from enum import StrEnum

class StartedBy(StrEnum):
    CONNECTION = "connection"
    KEY = "key"
    PERSON = "person"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "StartedBy":
        # The API may add a value later (its contract allows it): an unknown one is kept as a plain value.
        member = str.__new__(cls, str(value))
        member._name_ = str(value).upper()
        member._value_ = str(value)
        return member
