import base64
import json
from datetime import UTC, datetime, timedelta

import pytest
from standardwebhooks.webhooks import Webhook

from zaer import webhooks

SECRET = "whsec_" + base64.b64encode(b"a test secret of thirty two by.").decode()
BODY = json.dumps(
    {"id": "evt_1", "type": "run.finished", "created_at": "2026-11-17T10:00:00Z", "data": {"run_id": "run_1"}}
)


def signed(at: datetime, message_id: str = "msg_1", secret: str = SECRET) -> dict[str, str]:
    signature = Webhook(secret).sign(message_id, at, BODY)
    return {"webhook-id": message_id, "webhook-timestamp": str(int(at.timestamp())), "webhook-signature": signature}


def test_a_fresh_message_checks_out_once_and_its_repeat_is_refused() -> None:
    checker = webhooks.Checker(SECRET)
    headers = signed(datetime.now(UTC))

    event = checker.verify(BODY, headers)

    assert event["type"] == "run.finished" and event["created_at"] == "2026-11-17T10:00:00Z"
    with pytest.raises(webhooks.InvalidWebhook, match="Seen before"):
        checker.verify(BODY, headers)


@pytest.mark.parametrize(
    "headers",
    [
        pytest.param(signed(datetime.now(UTC) - timedelta(minutes=6)), id="six-minutes-old"),
        pytest.param(
            signed(datetime.now(UTC), secret="whsec_" + base64.b64encode(b"another secret entirely, 32 by").decode()),
            id="wrong-secret",
        ),
    ],
)
def test_an_old_or_wrongly_signed_message_is_refused(headers: dict[str, str]) -> None:
    with pytest.raises(webhooks.InvalidWebhook):
        webhooks.verify(BODY, headers, SECRET)
