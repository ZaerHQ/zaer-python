from enum import StrEnum

class LiveTable(StrEnum):
    AUDIENCE = "audience"
    ISSUES = "issues"
    JOURNEYS = "journeys"
    PAGES = "pages"
    SEARCH = "search"
    SPEED = "speed"
    VISITS = "visits"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "LiveTable":
        # The API may add a value later (its contract allows it): an unknown one is kept as a plain value.
        member = str.__new__(cls, str(value))
        member._name_ = str(value).upper()
        member._value_ = str(value)
        return member
