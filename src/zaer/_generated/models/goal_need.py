from enum import StrEnum

class GoalNeed(StrEnum):
    ACCOUNT = "account"
    ADDRESS = "address"
    CARD = "card"
    CONTACT = "contact"
    FORM = "form"
    IDENTITY = "identity"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "GoalNeed":
        # The API may add a value later (its contract allows it): an unknown one is kept as a plain value.
        member = str.__new__(cls, str(value))
        member._name_ = str(value).upper()
        member._value_ = str(value)
        return member
