from enum import StrEnum

class LinkAction(StrEnum):
    BACK = "back"
    CLOSE = "close"
    NAVIGATE = "navigate"
    OVERLAY = "overlay"
    SCROLL_TO = "scroll_to"
    SWAP = "swap"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "LinkAction":
        # The API may add a value later (its contract allows it): an unknown one is kept as a plain value.
        member = str.__new__(cls, str(value))
        member._name_ = str(value).upper()
        member._value_ = str(value)
        return member
