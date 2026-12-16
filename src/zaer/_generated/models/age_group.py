from enum import StrEnum

class AgeGroup(StrEnum):
    CHILD = "child"
    ELDERLY = "elderly"
    MIDDLE_AGED = "middle_aged"
    TEEN = "teen"
    YOUNG_ADULT = "young_adult"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "AgeGroup":
        # The API may add a value later (its contract allows it): an unknown one is kept as a plain value.
        member = str.__new__(cls, str(value))
        member._name_ = str(value).upper()
        member._value_ = str(value)
        return member
