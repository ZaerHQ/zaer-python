import asyncio
import subprocess
import sys
from pathlib import Path

import pytest

from tests.fake import EXAMPLE_RUN, FakeApi
from zaer import AsyncZaer, Severity, Zaer
from zaer._generated.models.notice_code import NoticeCode

ROOT = Path(__file__).resolve().parents[1]


def test_the_readmes_first_sample_prints_the_score_line(fake: FakeApi, client: Zaer) -> None:
    run = client.runs.get("example")
    titles = [issue.title for issue in client.report.issues("example", severity=Severity.BLOCKS_THE_GOAL)]

    assert run.score is not None and run.score.text == "65 · 63 to 66 · Needs work"
    assert titles and titles[0].startswith("When a payment fails")
    assert fake.calls[-1] == "GET /v1/example/issues"


def test_the_async_client_reads_the_same(aclient: AsyncZaer) -> None:
    async def read() -> str:
        async with aclient:
            score = (await aclient.runs.get("example")).score
            assert score is not None
            return score.text

    assert asyncio.run(read()) == "65 · 63 to 66 · Needs work"


def test_the_key_comes_from_the_environment_or_is_asked_for(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("ZAER_API_KEY", raising=False)
    with pytest.raises(ValueError, match="ZAER_API_KEY"):
        Zaer()
    monkeypatch.setenv("ZAER_API_KEY", "zaer_key_env")
    assert Zaer() is not None


def test_a_severity_from_the_enum_type_checks() -> None:
    sample = ROOT / "tests" / "typed_sample.py"
    sample.write_text(
        'from zaer import Severity, Zaer\n\nclient = Zaer(api_key="k")\nissues = client.report.issues("example", severity=Severity.BLOCKS_THE_GOAL)\n'
    )
    try:
        done = subprocess.run(
            [sys.executable, "-m", "mypy", str(sample)], check=False, capture_output=True, text=True, cwd=ROOT
        )
    finally:
        sample.unlink()
    assert done.returncode == 0, done.stdout


def test_a_value_the_api_adds_later_is_kept_instead_of_breaking_the_read(
    monkeypatch: pytest.MonkeyPatch, client: Zaer
) -> None:
    later = {**EXAMPLE_RUN, "state": "a_later_state"}
    later["notices"] = [{"code": "a_later_notice", "refusal": None, "text": "Something new."}]
    monkeypatch.setitem(sys.modules["tests.fake"].__dict__, "EXAMPLE_RUN", later)

    run = client.runs.get("example")

    assert run.state == "a_later_state" and str(run.state) == "a_later_state"
    assert run.notices[0].code == "a_later_notice" and run.notices[0].text == "Something new."
    assert NoticeCode("a_later_notice") is not None and Severity("blocks_the_goal") is Severity.BLOCKS_THE_GOAL
