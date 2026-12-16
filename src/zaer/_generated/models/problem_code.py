from enum import StrEnum

class ProblemCode(StrEnum):
    AREA_OUTSIDE_SCREEN = "area_outside_screen"
    BAD_FILE = "bad_file"
    BAD_REQUEST = "bad_request"
    BALANCE_SHORT = "balance_short"
    BROWSER_NOT_ALLOWED = "browser_not_allowed"
    CAP_REACHED = "cap_reached"
    CHECK_PENDING = "check_pending"
    COUPON_TRIES = "coupon_tries"
    DAILY_LIMIT = "daily_limit"
    DRAFT_EXPIRED = "draft_expired"
    DRAFT_LIMIT = "draft_limit"
    DRAFT_NOT_READY = "draft_not_ready"
    ENGINE_UNAVAILABLE = "engine_unavailable"
    FORM_ERROR = "form_error"
    GOAL_REFUSED = "goal_refused"
    IDEMPOTENCY_MISMATCH = "idempotency_mismatch"
    NOT_ALLOWED = "not_allowed"
    NOT_A_DRAFT = "not_a_draft"
    NOT_COMPARABLE = "not_comparable"
    NOT_FOUND = "not_found"
    NOT_REVIEWED = "not_reviewed"
    NO_STATUS_HERE = "no_status_here"
    OUTSIDE_SPENDING_PAUSED = "outside_spending_paused"
    PERMISSION_MISSING = "permission_missing"
    PERSON_MUST_START = "person_must_start"
    PICTURES_KEPT_INSIDE = "pictures_kept_inside"
    PICTURE_REFUSED = "picture_refused"
    PRICE_CHANGED = "price_changed"
    PRODUCT_NOT_LISTED = "product_not_listed"
    PRO_NEEDED = "pro_needed"
    RUNS_PAUSED = "runs_paused"
    SERVER_ERROR = "server_error"
    SITE_ADULTS_ONLY = "site_adults_only"
    SITE_NOT_ALLOWED = "site_not_allowed"
    SITE_PRIVATE = "site_private"
    SITE_UNREACHABLE = "site_unreachable"
    TOKEN_EXPIRED = "token_expired"
    TOO_MANY_CALLS = "too_many_calls"
    TOO_MANY_SCREENS = "too_many_screens"
    UNAUTHENTICATED = "unauthenticated"
    UNKNOWN_SCREEN = "unknown_screen"
    UPLOAD_NOT_READY = "upload_not_ready"
    WORDS_REFUSED = "words_refused"
    WRONG_DOOR = "wrong_door"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "ProblemCode":
        # The API may add a value later (its contract allows it): an unknown one is kept as a plain value.
        member = str.__new__(cls, str(value))
        member._name_ = str(value).upper()
        member._value_ = str(value)
        return member
