from enum import StrEnum

class TechnicalPart(StrEnum):
    ACCESSIBILITY = "accessibility"
    CONTRAST = "contrast"
    ERRORS = "errors"
    FONTS = "fonts"
    IMAGES = "images"
    SECURITY = "security"
    SEO = "seo"
    SPEED = "speed"
    WEIGHT = "weight"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "TechnicalPart":
        # The API may add a value later (its contract allows it): an unknown one is kept as a plain value.
        member = str.__new__(cls, str(value))
        member._name_ = str(value).upper()
        member._value_ = str(value)
        return member
