from enum import StrEnum

class FixEffect(StrEnum):
    CLEARER_WORDS = "clearer_words"
    EASIER_TO_READ = "easier_to_read"
    EASIER_TO_TAP = "easier_to_tap"
    LESS_CROWDED = "less_crowded"
    SEEN_SOONER = "seen_sooner"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "FixEffect":
        # The API may add a value later (its contract allows it): an unknown one is kept as a plain value.
        member = str.__new__(cls, str(value))
        member._name_ = str(value).upper()
        member._value_ = str(value)
        return member
