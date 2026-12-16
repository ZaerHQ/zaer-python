from enum import StrEnum

class StepAction(StrEnum):
    ABANDON = "abandon"
    BACK = "back"
    DISMISS_DIALOG = "dismiss_dialog"
    DOUBLE_TAP = "double_tap"
    DRAG = "drag"
    HOVER = "hover"
    PINCH = "pinch"
    SCROLL = "scroll"
    SELECT_OPTION = "select_option"
    SELECT_TEXT = "select_text"
    SOLVE_CAPTCHA = "solve_captcha"
    TAP = "tap"
    TYPE = "type"
    UPLOAD = "upload"
    WAIT = "wait"
    ZOOM = "zoom"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "StepAction":
        # The API may add a value later (its contract allows it): an unknown one is kept as a plain value.
        member = str.__new__(cls, str(value))
        member._name_ = str(value).upper()
        member._value_ = str(value)
        return member
