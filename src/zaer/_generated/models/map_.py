from enum import StrEnum

class Map(StrEnum):
    ATTENTION = "attention"
    CLUTTER = "clutter"
    DISTRACTION = "distraction"
    EYE_MODEL = "eye_model"
    FRICTION = "friction"
    GAZE_PATH = "gaze_path"
    HARD_TO_FIND = "hard_to_find"
    HARD_TO_READ = "hard_to_read"
    LEADS_TO_THE_GOAL = "leads_to_the_goal"
    LOOKS_CLICKABLE = "looks_clickable"
    MODEL_ATTENTION = "model_attention"
    PRESSURE = "pressure"
    READING_PATTERN = "reading_pattern"
    SKIPPED_AS_AN_AD = "skipped_as_an_ad"
    TRUST = "trust"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "Map":
        # The API may add a value later (its contract allows it): an unknown one is kept as a plain value.
        member = str.__new__(cls, str(value))
        member._name_ = str(value).upper()
        member._value_ = str(value)
        return member
