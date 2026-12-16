import pytest

from tests.fake import FakeApi
from zaer import AsyncZaer, Zaer


@pytest.fixture
def fake() -> FakeApi:
    return FakeApi()


@pytest.fixture
def client(fake: FakeApi) -> Zaer:
    return Zaer(api_key="zaer_key_test", base_url="https://api.test", transport=fake.transport())


@pytest.fixture
def aclient(fake: FakeApi) -> AsyncZaer:
    return AsyncZaer(api_key="zaer_key_test", base_url="https://api.test", transport=fake.transport())
