from enum import StrEnum

class CheckNotice(StrEnum):
    ELEMENTS_FROM_MODEL = "elements_from_model"
    ELEMENTS_UNAVAILABLE = "elements_unavailable"
    EYE_UNAVAILABLE = "eye_unavailable"
    MAPS_ARE_ESTIMATES = "maps_are_estimates"
    REVIEW_FIRST_SCREENS = "review_first_screens"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "CheckNotice":
        # The API may add a value later (its contract allows it): an unknown one is kept as a plain value.
        member = str.__new__(cls, str(value))
        member._name_ = str(value).upper()
        member._value_ = str(value)
        return member
