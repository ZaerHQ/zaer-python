from enum import StrEnum

class Permission(StrEnum):
    CHANGE_ISSUES = "change_issues"
    CHECK_PICTURES = "check_pictures"
    MANAGE_LIVE = "manage_live"
    READ_LIVE = "read_live"
    READ_REPORTS = "read_reports"
    SHARE = "share"
    START_RUNS = "start_runs"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "Permission":
        # The API may add a value later (its contract allows it): an unknown one is kept as a plain value.
        member = str.__new__(cls, str(value))
        member._name_ = str(value).upper()
        member._value_ = str(value)
        return member
