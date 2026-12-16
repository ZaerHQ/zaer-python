from enum import StrEnum

class NotSimulatedKind(StrEnum):
    CHANGE_TO = "change_to"
    CONDITION = "condition"
    DRAG = "drag"
    FIXED_LAYER = "fixed_layer"
    HOVER = "hover"
    KEY = "key"
    MEDIA = "media"
    VARIABLE = "variable"
    WEB_LINK = "web_link"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "NotSimulatedKind":
        # The API may add a value later (its contract allows it): an unknown one is kept as a plain value.
        member = str.__new__(cls, str(value))
        member._name_ = str(value).upper()
        member._value_ = str(value)
        return member
