import asyncio

from zaer import AsyncZaer, Zaer


def test_a_list_walks_every_page(client: Zaer) -> None:
    assert [run.id[-1] for run in client.runs.list()] == ["0", "1", "2"]


def test_the_async_list_walks_them_too(aclient: AsyncZaer) -> None:
    async def walk() -> list[str]:
        return [run.id[-1] async for run in aclient.runs.list()]

    assert asyncio.run(walk()) == ["0", "1", "2"]
