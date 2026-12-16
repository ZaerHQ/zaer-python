from enum import StrEnum

class NoticeCode(StrEnum):
    BOT_CHECK = "bot_check"
    COST_CAP = "cost_cap"
    DESIGN_TEST = "design_test"
    FEWER_VISITORS = "fewer_visitors"
    LOOK_ONLY = "look_only"
    OUR_ERROR = "our_error"
    QUICK_CHECK_FAILED = "quick_check_failed"
    REFUSED = "refused"
    STOPPED = "stopped"
    STUCK = "stuck"
    VISITORS_LOST = "visitors_lost"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "NoticeCode":
        # The API may add a value later (its contract allows it): an unknown one is kept as a plain value.
        member = str.__new__(cls, str(value))
        member._name_ = str(value).upper()
        member._value_ = str(value)
        return member
