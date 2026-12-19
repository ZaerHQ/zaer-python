import asyncio

import httpx
import pytest

from zaer import AsyncZaer, Zaer
from zaer._generated.models import Upload

LINK = "https://store.test/one?sig=x"


def upload() -> Upload:
    size = {"width": None, "height": None, "bytes": None, "max_bytes": 1, "max_pixels": 1}
    link = {"put_url": LINK, "put_headers": {"x-ms-blob-type": "BlockBlob", "Content-Type": "image/png"}}
    made = {"id": "upl_1", "state": "waiting", "refusal": None, "file_name": "one.png", "type": "png"}
    return Upload.from_dict({**made, **link, **size, "expires_at": "2026-12-19T10:00:00Z"})


class Store:
    """The address a picture is sent to: it isn't Zaer's API, so it must never see the key."""

    def __init__(self, status: int = 201) -> None:
        self.status = status
        self.sent: list[httpx.Request] = []

    def handle(self, request: httpx.Request) -> httpx.Response:
        self.sent.append(request)
        return httpx.Response(self.status)

    def check(self) -> None:
        (request,) = self.sent
        assert request.method == "PUT" and str(request.url) == LINK and request.content == b"picture"
        assert request.headers["x-ms-blob-type"] == "BlockBlob" and request.headers["content-type"] == "image/png"
        assert "authorization" not in request.headers
        assert "zaer_key" not in str(request.headers.raw)


def test_a_picture_goes_to_its_link_without_the_key() -> None:
    store = Store()
    with Zaer(api_key="zaer_key_test", transport=httpx.MockTransport(store.handle)) as client:
        client.pictures.send(upload(), b"picture")
    store.check()


def test_the_async_client_sends_it_without_the_key_too() -> None:
    store = Store()

    async def send() -> None:
        async with AsyncZaer(api_key="zaer_key_test", transport=httpx.MockTransport(store.handle)) as client:
            await client.pictures.send(upload(), b"picture")

    asyncio.run(send())
    store.check()


def test_a_call_to_the_api_still_sends_the_key() -> None:
    sent: list[httpx.Request] = []

    def answer(request: httpx.Request) -> httpx.Response:
        sent.append(request)
        return httpx.Response(200, json={"items": [], "next_cursor": None})

    with Zaer(api_key="zaer_key_test", transport=httpx.MockTransport(answer)) as client:
        list(client.runs.list())
    assert [request.headers["authorization"] for request in sent] == ["Bearer zaer_key_test"]


def test_a_link_that_refuses_the_picture_raises() -> None:
    store = Store(403)
    client = Zaer(api_key="zaer_key_test", transport=httpx.MockTransport(store.handle))
    with client, pytest.raises(httpx.HTTPStatusError):
        client.pictures.send(upload(), b"picture")
