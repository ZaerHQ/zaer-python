from enum import StrEnum

class Refusal(StrEnum):
    COST_CAP = "cost_cap"
    DAILY_LIMIT = "daily_limit"
    FORM_ERROR = "form_error"
    GOAL_REFUSED = "goal_refused"
    PICTURE_REFUSED = "picture_refused"
    SITE_ADULTS_ONLY = "site_adults_only"
    SITE_NOT_ALLOWED = "site_not_allowed"
    SITE_PRIVATE = "site_private"
    SITE_UNREACHABLE = "site_unreachable"
    WORDS_REFUSED = "words_refused"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "Refusal":
        # The API may add a value later (its contract allows it): an unknown one is kept as a plain value.
        member = str.__new__(cls, str(value))
        member._name_ = str(value).upper()
        member._value_ = str(value)
        return member
