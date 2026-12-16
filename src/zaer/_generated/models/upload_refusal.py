from enum import StrEnum

class UploadRefusal(StrEnum):
    NOT_A_PICTURE = "not_a_picture"
    TOO_BIG = "too_big"
    TOO_MANY_PIXELS = "too_many_pixels"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "UploadRefusal":
        # The API may add a value later (its contract allows it): an unknown one is kept as a plain value.
        member = str.__new__(cls, str(value))
        member._name_ = str(value).upper()
        member._value_ = str(value)
        return member
