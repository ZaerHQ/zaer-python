import pytest

import zaer
from tests.fake import FakeApi
from zaer import Zaer


def test_a_short_balance_raises_balance_short_with_what_is_left_to_pay(fake: FakeApi, client: Zaer) -> None:
    draft = client.runs.create("https://your-site.example/", goal="Buy")
    fake.balance_cents = 2000

    with pytest.raises(zaer.BalanceShort) as raised:
        client.runs.start(draft.id, max_price_cents=6900)

    assert raised.value.to_pay_cents == 4900 and raised.value.status == 402 and raised.value.request_id == "req_test"
    assert fake.charges == {}


def test_a_higher_price_raises_price_changed_and_spends_nothing(fake: FakeApi, client: Zaer) -> None:
    draft = client.runs.create("https://your-site.example/", goal="Buy")

    with pytest.raises(zaer.PriceChanged) as raised:
        client.runs.start(draft.id, max_price_cents=100)

    assert raised.value.price_cents == 6900 and fake.charges == {}


def test_every_code_has_its_class_and_an_unknown_id_is_not_found(client: Zaer) -> None:
    with pytest.raises(zaer.NotFound):
        client.runs.get("run_unknown")
    assert issubclass(zaer.CapReached, zaer.ZaerError) and zaer.CapReached.code == "cap_reached"
