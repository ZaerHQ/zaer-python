import pytest

from tests.fake import FakeApi
from zaer import Zaer, ZaerConnectionError


def test_a_dropped_start_is_tried_again_and_charged_once(fake: FakeApi, client: Zaer) -> None:
    draft = client.runs.create("https://your-site.example/", goal="Buy")
    fake.drop_next_start = True

    run = client.runs.start(draft.id, max_price_cents=6900)

    assert run.state == "running" and fake.charges == {draft.id: 1}
    assert [call for call in fake.calls if call.endswith("/start")] == [f"POST /v1/runs/{draft.id}/start"] * 2


def test_a_dropped_create_sends_the_same_key_and_makes_one_draft(fake: FakeApi, client: Zaer) -> None:
    fake.drop_next_create = True

    draft = client.runs.create("https://your-site.example/", goal="Buy")

    assert len(fake.runs) == 1 and draft.id in fake.runs


def test_after_the_retries_a_connection_error(fake: FakeApi) -> None:
    import httpx

    def down(request: httpx.Request) -> httpx.Response:
        raise httpx.ConnectError("down", request=request)

    client = Zaer(api_key="k", base_url="https://api.test", transport=httpx.MockTransport(down), retries=1)
    with pytest.raises(ZaerConnectionError):
        client.runs.get("example")
