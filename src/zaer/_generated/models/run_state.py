from enum import StrEnum

class RunState(StrEnum):
    CANCELLED = "cancelled"
    DONE = "done"
    DRAFT = "draft"
    EXPIRED = "expired"
    FAILED = "failed"
    QUEUED = "queued"
    REFUSED = "refused"
    REVIEWING = "reviewing"
    RUNNING = "running"
    STOPPED = "stopped"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "RunState":
        # The API may add a value later (its contract allows it): an unknown one is kept as a plain value.
        member = str.__new__(cls, str(value))
        member._name_ = str(value).upper()
        member._value_ = str(value)
        return member
