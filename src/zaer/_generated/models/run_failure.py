from enum import StrEnum

class RunFailure(StrEnum):
    BOT_CHECK = "bot_check"
    OUR_ERROR = "our_error"
    QUICK_CHECK_FAILED = "quick_check_failed"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "RunFailure":
        # The API may add a value later (its contract allows it): an unknown one is kept as a plain value.
        member = str.__new__(cls, str(value))
        member._name_ = str(value).upper()
        member._value_ = str(value)
        return member
