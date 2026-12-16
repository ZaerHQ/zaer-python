from enum import StrEnum

class NoScore(StrEnum):
    BOT_CHECK = "bot_check"
    DOESNT_COUNT = "doesnt_count"
    LOOK_ONLY = "look_only"
    NOT_READY = "not_ready"
    NO_EXPERIENCE = "no_experience"
    STOPPED = "stopped"
    TOO_FEW_VISITORS = "too_few_visitors"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "NoScore":
        # The API may add a value later (its contract allows it): an unknown one is kept as a plain value.
        member = str.__new__(cls, str(value))
        member._name_ = str(value).upper()
        member._value_ = str(value)
        return member
