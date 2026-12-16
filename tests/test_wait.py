from tests.fake import FakeApi
from zaer import Zaer


def test_create_and_wait_makes_a_draft_starts_it_once_and_waits_to_the_end(fake: FakeApi, client: Zaer) -> None:
    run = client.runs.create_and_wait("https://your-site.example/", goal="Buy a duvet cover", max_price_cents=6900)

    assert run.state == "done" and run.score is not None and run.score.text == "65 · 63 to 66 · Needs work"
    assert list(fake.charges.values()) == [1]
    assert [call for call in fake.calls if call.endswith("/start")] == [f"POST /v1/runs/{run.id}/start"]


def test_get_asks_for_50_seconds_at_most(fake: FakeApi, client: Zaer) -> None:
    import httpx

    seen: list[str] = []
    handler = fake.handle

    def spy(request: httpx.Request) -> httpx.Response:
        seen.append(request.url.params.get("wait", ""))
        return handler(request)

    waiting = Zaer(api_key="k", base_url="https://api.test", transport=httpx.MockTransport(spy))
    waiting.runs.get("example", wait=120)

    assert seen == ["50"]
