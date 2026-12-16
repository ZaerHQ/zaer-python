from enum import StrEnum

class Clarity(StrEnum):
    A_LITTLE_UNSURE = "a_little_unsure"
    CLEAR_ON_WHAT_TO_DO = "clear_on_what_to_do"
    CONFUSED = "confused"
    LOST = "lost"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "Clarity":
        # The API may add a value later (its contract allows it): an unknown one is kept as a plain value.
        member = str.__new__(cls, str(value))
        member._name_ = str(value).upper()
        member._value_ = str(value)
        return member
