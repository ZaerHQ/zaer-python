from enum import StrEnum

class ShareExpiry(StrEnum):
    REPORT_DELETED = "report_deleted"
    VALUE_0 = "7_days"
    VALUE_1 = "30_days"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "ShareExpiry":
        # The API may add a value later (its contract allows it): an unknown one is kept as a plain value.
        member = str.__new__(cls, str(value))
        member._name_ = str(value).upper()
        member._value_ = str(value)
        return member
