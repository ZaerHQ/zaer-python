"""
Checking the webhooks Zaer sends (Standard Webhooks): the signature with your `whsec_...` secret, a timestamp at
most 5 minutes old, and each `webhook-id` once. A message's body: `{id, type, created_at, data}`.

    from zaer import webhooks
    checker = webhooks.Checker("whsec_...")
    event = checker.verify(request.body, request.headers)   # raises webhooks.InvalidWebhook
"""

from collections import OrderedDict
from collections.abc import Mapping
from typing import Any

from standardwebhooks.webhooks import Webhook, WebhookVerificationError

SEEN_MOST = 10_000


class InvalidWebhook(Exception):
    """A wrong signature, a timestamp more than 5 minutes off, or a message seen before."""


class Checker:
    """Checks messages for one webhook secret, and remembers the last `SEEN_MOST` ids to drop repeats."""

    def __init__(self, secret: str) -> None:
        self._webhook = Webhook(secret)
        self._seen: OrderedDict[str, None] = OrderedDict()

    def verify(self, payload: bytes | str, headers: Mapping[str, str]) -> dict[str, Any]:
        """The message's body, once its signature and time check out and its id is new."""
        lowered = {name.lower(): value for name, value in headers.items()}
        message_id = lowered.get("webhook-id", "")
        if message_id in self._seen:
            raise InvalidWebhook(f"Seen before: {message_id}.")
        try:
            body = self._webhook.verify(payload, lowered)
        except WebhookVerificationError as error:
            raise InvalidWebhook(str(error)) from error
        self._seen[message_id] = None
        if len(self._seen) > SEEN_MOST:
            self._seen.popitem(last=False)
        return dict(body)


def verify(payload: bytes | str, headers: Mapping[str, str], secret: str) -> dict[str, Any]:
    """One message, checked with no memory of earlier ids (use a `Checker` to drop repeats)."""
    return Checker(secret).verify(payload, headers)
