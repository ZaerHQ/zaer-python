from enum import StrEnum

class Feeling(StrEnum):
    ANXIETY = "anxiety"
    BEST_LEAD = "best_lead"
    CONFIDENCE = "confidence"
    EFFORT = "effort"
    FRUSTRATION = "frustration"
    PROGRESS = "progress"
    TRUST = "trust"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "Feeling":
        # The API may add a value later (its contract allows it): an unknown one is kept as a plain value.
        member = str.__new__(cls, str(value))
        member._name_ = str(value).upper()
        member._value_ = str(value)
        return member
