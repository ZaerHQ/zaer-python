"""What the blocking and the async clients share: addresses, retries, how an answer becomes data or an error."""

import os
from typing import Any
from urllib.parse import quote

import httpx

from zaer._problems import BY_CODE
from zaer.errors import ZaerError

API = "https://api.zaer.ai"
EXAMPLE = "example"
RETRY_STATUS = frozenset({429, 502, 503, 504})
RETRIES = 2
WAIT_MOST = 50
VERSION = "0.1.0"
_EXAMPLE_PREFIXES = {
    "run_id": ("/v1/runs/{run_id}", "/v1/example"),
    "site_id": ("/v1/live/sites/{site_id}", "/v1/example/live"),
}


def api_key(given: str | None) -> str:
    key = given or os.environ.get("ZAER_API_KEY")
    if not key:
        raise ValueError("Pass api_key, or set ZAER_API_KEY: a key from zaer.ai, Account, Connections, Keys.")
    return key


def path_of(template: str, **ids: str) -> str:
    """The path with its ids filled in; `example` as a run or site id reads the free example's own paths."""
    for name, (prefix, example) in _EXAMPLE_PREFIXES.items():
        if ids.get(name) == EXAMPLE and template.startswith(prefix):
            template = example + template[len(prefix) :]
    return template.format(**{name: quote(str(value), safe="") for name, value in ids.items()})


def clean(params: dict[str, Any] | None) -> dict[str, Any]:
    return {
        name: str(value) if hasattr(value, "value") else value
        for name, value in (params or {}).items()
        if value is not None
    }


def retry_after(response: httpx.Response, attempt: int) -> float:
    try:
        return min(float(response.headers.get("retry-after", "")), 60.0)
    except ValueError:
        return 0.5 * 2**attempt


def answer(response: httpx.Response) -> Any:
    """The answer's JSON (None when empty); a problem raises its code's class."""
    if response.is_success:
        return response.json() if response.content else None
    try:
        body = response.json()
    except ValueError:
        body = {}
    if not isinstance(body, dict):
        body = {}
    code = str(body.get("code") or ("not_found" if response.status_code == 404 else "server_error"))
    own = {k: v for k, v in body.items() if k not in {"type", "title", "status", "code", "detail", "request_id"}}
    error = BY_CODE.get(code, ZaerError)
    raise error(
        response.status_code, code, str(body.get("detail") or response.reason_phrase), body.get("request_id"), own
    )
