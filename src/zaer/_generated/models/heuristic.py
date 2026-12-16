from enum import StrEnum

class Heuristic(StrEnum):
    CONSISTENCY = "consistency"
    ERROR_PREVENTION = "error_prevention"
    ERROR_RECOVERY = "error_recovery"
    FLEXIBILITY = "flexibility"
    HELP = "help"
    MATCH_REAL_WORLD = "match_real_world"
    MINIMALIST_DESIGN = "minimalist_design"
    RECOGNITION_OVER_RECALL = "recognition_over_recall"
    USER_CONTROL = "user_control"
    VISIBILITY_OF_STATUS = "visibility_of_status"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "Heuristic":
        # The API may add a value later (its contract allows it): an unknown one is kept as a plain value.
        member = str.__new__(cls, str(value))
        member._name_ = str(value).upper()
        member._value_ = str(value)
        return member
