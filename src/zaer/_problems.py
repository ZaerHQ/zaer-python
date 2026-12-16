# Written by tools/generate.py from the pinned schema: change that, then run it.

"""One error class per problem code of the API."""

from typing import Any

from zaer.errors import ZaerError


class BadRequest(ZaerError):
    """`bad_request`: 400 `bad_request`: not JSON, a bad cursor."""

    code = "bad_request"


class Unauthenticated(ZaerError):
    """`unauthenticated`: 401 `unauthenticated`: no key or token, or one that is unknown, off or ended."""

    code = "unauthenticated"


class TokenExpired(ZaerError):
    """`token_expired`: 401 `token_expired`: an app's access token past its hour: refresh it."""

    code = "token_expired"


class PermissionMissing(ZaerError):
    """`permission_missing`: 403 `permission_missing`: the key or connection lacks the permission."""

    code = "permission_missing"
    needed: Any | None


class NotAllowed(ZaerError):
    """`not_allowed`: 403 `not_allowed`: the person's team role can't (a viewer starting a run)."""

    code = "not_allowed"


class WrongDoor(ZaerError):
    """`wrong_door`: 403 `wrong_door`: a token made for the MCP used on the API."""

    code = "wrong_door"


class BrowserNotAllowed(ZaerError):
    """`browser_not_allowed`: 403 `browser_not_allowed`: a key, or a token of an app not marked for browser frames, with an `Origin`."""

    code = "browser_not_allowed"


class NotFound(ZaerError):
    """`not_found`: 404 `not_found`: no such thing, another team's, or a part that is switched off."""

    code = "not_found"


class CapReached(ZaerError):
    """`cap_reached`: 402 `cap_reached`: the monthly cap would be passed."""

    code = "cap_reached"
    cap_cents: int | None
    spent_cents: int | None
    left_cents: int | None
    currency: str | None
    whose: Any | None


class FormError(ZaerError):
    """`form_error`: 422 `form_error`: a wrong field."""

    code = "form_error"
    errors: list[Any] | None


class TooManyCalls(ZaerError):
    """`too_many_calls`: 429 `too_many_calls`: a limit of `GET /v1/limits`. `Retry-After` says when."""

    code = "too_many_calls"
    retry_after_s: int | None


class OutsideSpendingPaused(ZaerError):
    """`outside_spending_paused`: 503 `outside_spending_paused`: Zaer paused spending by keys and apps for a short while. Nothing was spent."""

    code = "outside_spending_paused"


class ServerError(ZaerError):
    """`server_error`: server error"""

    code = "server_error"


class EngineUnavailable(ZaerError):
    """`engine_unavailable`: 503 `engine_unavailable`: Zaer's test engine isn't answering. Nothing was spent: try again shortly."""

    code = "engine_unavailable"


class NotReviewed(ZaerError):
    """`not_reviewed`: 409 `not_reviewed`: the run has no report yet."""

    code = "not_reviewed"


class NoStatusHere(ZaerError):
    """`no_status_here`: 409 `no_status_here`: a visitors' issue no expert finding joins has no status to set."""

    code = "no_status_here"


class NotComparable(ZaerError):
    """`not_comparable`: 422 `not_comparable`: the runs are of different sites."""

    code = "not_comparable"


class ProNeeded(ZaerError):
    """`pro_needed`: 402 `pro_needed`: a Zaer Live part that is Pro, on a Free site. `feature` names the Pro part."""

    code = "pro_needed"
    feature: str | None


class ProductNotListed(ZaerError):
    """`product_not_listed`: 403 `product_not_listed`: a full run on a product that isn't on the team's list. Its owner adds it on zaer.ai."""

    code = "product_not_listed"
    add_product_url: str | None


class GoalRefused(ZaerError):
    """`goal_refused`: 403 `goal_refused`: Zaer won't run this goal."""

    code = "goal_refused"


class SitePrivate(ZaerError):
    """`site_private`: 403 `site_private`: the address is private or local."""

    code = "site_private"


class SiteUnreachable(ZaerError):
    """`site_unreachable`: 403 `site_unreachable`: Zaer can't open the site."""

    code = "site_unreachable"


class SiteNotAllowed(ZaerError):
    """`site_not_allowed`: 403 `site_not_allowed`: Zaer doesn't test this kind of site."""

    code = "site_not_allowed"


class SiteAdultsOnly(ZaerError):
    """`site_adults_only`: 403 `site_adults_only`: the site is for adults; children and teens can't visit it."""

    code = "site_adults_only"


class WordsRefused(ZaerError):
    """`words_refused`: 403 `words_refused`: words Zaer won't take, in the field `field` names when it names one."""

    code = "words_refused"


class PictureRefused(ZaerError):
    """`picture_refused`: 403 `picture_refused`: a picture or design Zaer won't check."""

    code = "picture_refused"


class BalanceShort(ZaerError):
    """`balance_short`: 402 `balance_short`: add to the balance on zaer.ai, or try /v1/example for free. Nothing was spent."""

    code = "balance_short"
    to_pay_cents: int | None
    currency: str | None
    example_url: str | None


class PriceChanged(ZaerError):
    """`price_changed`: 409 `price_changed`: `max_price_cents` is under the price now. Nothing was spent."""

    code = "price_changed"
    price_cents: int | None
    currency: str | None


class PersonMustStart(ZaerError):
    """`person_must_start`: 409 `person_must_start`: a person presses Start on the draft's page on zaer.ai. Nothing was spent."""

    code = "person_must_start"
    draft_url: str | None


class NotADraft(ZaerError):
    """`not_a_draft`: 409 `not_a_draft`: it isn't an open draft (it started, or was cancelled)."""

    code = "not_a_draft"


class DraftExpired(ZaerError):
    """`draft_expired`: 409 `draft_expired`: the draft's days are over. Run it again for a new one."""

    code = "draft_expired"


class DraftNotReady(ZaerError):
    """`draft_not_ready`: 409 `draft_not_ready`: something is missing before it can start."""

    code = "draft_not_ready"
    reasons: list[Any] | None


class IdempotencyMismatch(ZaerError):
    """`idempotency_mismatch`: 409 `idempotency_mismatch`: the key came with another body, or the first request is still being made."""

    code = "idempotency_mismatch"


class DraftLimit(ZaerError):
    """`draft_limit`: 429 `draft_limit`: 5 open drafts, or 20 new ones today."""

    code = "draft_limit"
    which: Any | None
    retry_at: Any | None


class CouponTries(ZaerError):
    """`coupon_tries`: 429 `coupon_tries`: 5 wrong coupon codes today."""

    code = "coupon_tries"
    retry_at: Any | None


class RunsPaused(ZaerError):
    """`runs_paused`: 503 `runs_paused`: new runs are paused for a short while. Nothing was spent."""

    code = "runs_paused"


class DailyLimit(ZaerError):
    """`daily_limit`: 429 `daily_limit`: the tested site's runs for today, counted across all customers, are used up."""

    code = "daily_limit"
    retry_at: Any | None


class UploadNotReady(ZaerError):
    """`upload_not_ready`: 422 `upload_not_ready`: the upload isn't `ready` (still waiting for its file, or refused)."""

    code = "upload_not_ready"


class BadFile(ZaerError):
    """`bad_file`: 422 `bad_file`: the file isn't a PNG, JPEG or WebP picture within the limits."""

    code = "bad_file"


class UnknownScreen(ZaerError):
    """`unknown_screen`: 422 `unknown_screen`: a link or a not-simulated area names a screen the design doesn't have."""

    code = "unknown_screen"


class AreaOutsideScreen(ZaerError):
    """`area_outside_screen`: 422 `area_outside_screen`: an area reaches past its screen's edges."""

    code = "area_outside_screen"


class TooManyScreens(ZaerError):
    """`too_many_screens`: 422 `too_many_screens`: more than 30 screens or 300 links."""

    code = "too_many_screens"


class PicturesKeptInside(ZaerError):
    """`pictures_kept_inside`: 403 `pictures_kept_inside`: the run keeps its pictures inside Zaer: open them on zaer.ai."""

    code = "pictures_kept_inside"


class CheckPending(ZaerError):
    """`check_pending`: 409 `check_pending`: a picture check still going can't be deleted; delete it once it is ready or failed."""

    code = "check_pending"


BY_CODE: dict[str, type[ZaerError]] = {
    "bad_request": BadRequest,
    "unauthenticated": Unauthenticated,
    "token_expired": TokenExpired,
    "permission_missing": PermissionMissing,
    "not_allowed": NotAllowed,
    "wrong_door": WrongDoor,
    "browser_not_allowed": BrowserNotAllowed,
    "not_found": NotFound,
    "cap_reached": CapReached,
    "form_error": FormError,
    "too_many_calls": TooManyCalls,
    "outside_spending_paused": OutsideSpendingPaused,
    "server_error": ServerError,
    "engine_unavailable": EngineUnavailable,
    "not_reviewed": NotReviewed,
    "no_status_here": NoStatusHere,
    "not_comparable": NotComparable,
    "pro_needed": ProNeeded,
    "product_not_listed": ProductNotListed,
    "goal_refused": GoalRefused,
    "site_private": SitePrivate,
    "site_unreachable": SiteUnreachable,
    "site_not_allowed": SiteNotAllowed,
    "site_adults_only": SiteAdultsOnly,
    "words_refused": WordsRefused,
    "picture_refused": PictureRefused,
    "balance_short": BalanceShort,
    "price_changed": PriceChanged,
    "person_must_start": PersonMustStart,
    "not_a_draft": NotADraft,
    "draft_expired": DraftExpired,
    "draft_not_ready": DraftNotReady,
    "idempotency_mismatch": IdempotencyMismatch,
    "draft_limit": DraftLimit,
    "coupon_tries": CouponTries,
    "runs_paused": RunsPaused,
    "daily_limit": DailyLimit,
    "upload_not_ready": UploadNotReady,
    "bad_file": BadFile,
    "unknown_screen": UnknownScreen,
    "area_outside_screen": AreaOutsideScreen,
    "too_many_screens": TooManyScreens,
    "pictures_kept_inside": PicturesKeptInside,
    "check_pending": CheckPending,
}
