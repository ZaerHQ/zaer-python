from enum import StrEnum

class ScorePart(StrEnum):
    COMING_BACK = "coming_back"
    HOW_THE_VISIT_FELT = "how_the_visit_felt"
    ISSUES_ON_THEIR_PATH = "issues_on_their_path"
    REACHING_THE_GOAL = "reaching_the_goal"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "ScorePart":
        # The API may add a value later (its contract allows it): an unknown one is kept as a plain value.
        member = str.__new__(cls, str(value))
        member._name_ = str(value).upper()
        member._value_ = str(value)
        return member
