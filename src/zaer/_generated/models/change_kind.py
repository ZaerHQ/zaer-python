from enum import StrEnum

class ChangeKind(StrEnum):
    CONTRAST = "contrast"
    COPY = "copy"
    LAYOUT = "layout"
    PLACEMENT = "placement"
    SIZE = "size"
    SPACING = "spacing"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "ChangeKind":
        # The API may add a value later (its contract allows it): an unknown one is kept as a plain value.
        member = str.__new__(cls, str(value))
        member._name_ = str(value).upper()
        member._value_ = str(value)
        return member
