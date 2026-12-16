from enum import StrEnum

class VisitorState(StrEnum):
    BOT_CHECK = "bot_check"
    DONE = "done"
    FAILED = "failed"
    GAVE_UP = "gave_up"
    REACHED_GOAL = "reached_goal"
    RETRYING = "retrying"
    STOPPED = "stopped"
    VISITING = "visiting"
    WAITING = "waiting"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "VisitorState":
        # The API may add a value later (its contract allows it): an unknown one is kept as a plain value.
        member = str.__new__(cls, str(value))
        member._name_ = str(value).upper()
        member._value_ = str(value)
        return member
