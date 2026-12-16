"""A fake API for the tests: the free example's answers (saved from the API), drafts, starts and pages."""

import copy
import json
from pathlib import Path
from typing import Any

import httpx

DATA = Path(__file__).with_name("data")
EXAMPLE_RUN = json.loads((DATA / "example_run.json").read_text())
EXAMPLE_ISSUES = json.loads((DATA / "example_issues.json").read_text())
DRAFT = json.loads((DATA / "draft_run.json").read_text())


def problem(status: int, code: str, **fields: Any) -> httpx.Response:
    body = {"type": f"https://zaer.ai/developers/errors#{code}", "title": code, "status": status, "code": code}
    return httpx.Response(status, json={**body, "detail": f"{code} detail", "request_id": "req_test", **fields})


class FakeApi:
    """Counts what a real API would count: drafts made per Idempotency-Key, charges per run, calls per path."""

    def __init__(self) -> None:
        self.runs: dict[str, dict[str, Any]] = {}
        self.keys: dict[str, str] = {}
        self.charges: dict[str, int] = {}
        self.calls: list[str] = []
        self.drop_next_start = False
        self.drop_next_create = False
        self.balance_cents = 100_000
        self.reads_until_done = 2

    def transport(self) -> httpx.MockTransport:
        return httpx.MockTransport(self.handle)

    def handle(self, request: httpx.Request) -> httpx.Response:
        path, method = request.url.path, request.method
        self.calls.append(f"{method} {path}")
        if path == "/v1/example":
            return httpx.Response(200, json=EXAMPLE_RUN)
        if path == "/v1/example/issues":
            wanted = request.url.params.get("severity")
            items = [item for item in EXAMPLE_ISSUES["items"] if not wanted or item["severity"] == wanted]
            return httpx.Response(200, json={"items": items, "next_cursor": None})
        if path == "/v1/runs" and method == "POST":
            return self.create(request)
        if path == "/v1/runs" and method == "GET":
            return self.listed(request)
        parts = path.split("/")
        run = self.runs.get(parts[3]) if len(parts) > 3 else None
        if run is None:
            return problem(404, "not_found")
        if path.endswith("/start"):
            return self.start(request, run)
        return self.read(run)

    def create(self, request: httpx.Request) -> httpx.Response:
        key = request.headers.get("idempotency-key", "")
        if key in self.keys:
            return httpx.Response(201, json=self.runs[self.keys[key]])
        body = json.loads(request.content)
        run = copy.deepcopy(DRAFT)
        run_id = f"run_{len(self.runs):032d}"
        run.update(id=run_id, address=body["address"], goal=body.get("goal"))
        self.runs[run_id], self.keys[key] = run, run_id
        if self.drop_next_create:
            self.drop_next_create = False
            raise httpx.ConnectError("dropped after the draft was made", request=request)
        return httpx.Response(201, json=run)

    def start(self, request: httpx.Request, run: dict[str, Any]) -> httpx.Response:
        price = run["draft"]["price"]["price_cents"]
        if run["state"] != "draft":
            return httpx.Response(202, json=run)  # a draft starts once: a second start answers the same run
        if json.loads(request.content)["max_price_cents"] < price:
            return problem(409, "price_changed", price_cents=price, currency="USD")
        if self.balance_cents < price:
            return problem(
                402,
                "balance_short",
                to_pay_cents=price - self.balance_cents,
                currency="USD",
                example_url="https://api.zaer.ai/v1/example",
            )
        self.charges[run["id"]] = self.charges.get(run["id"], 0) + 1
        run.update(state="running", status="running")
        if self.drop_next_start:
            self.drop_next_start = False
            raise httpx.ConnectError("dropped after the start went through", request=request)
        return httpx.Response(202, json=run)

    def read(self, run: dict[str, Any]) -> httpx.Response:
        if run["state"] == "running":
            self.reads_until_done -= 1
            if self.reads_until_done <= 0:
                done = {**copy.deepcopy(EXAMPLE_RUN), "id": run["id"], "address": run["address"], "goal": run["goal"]}
                run.clear()
                run.update(done)
        return httpx.Response(200, json=run)

    def listed(self, request: httpx.Request) -> httpx.Response:
        """Three runs, two a page."""
        runs = [{**copy.deepcopy(EXAMPLE_RUN), "id": f"run_{n:032d}"} for n in range(3)]
        start = int(request.url.params.get("cursor") or 0)
        nxt = str(start + 2) if start + 2 < len(runs) else None
        return httpx.Response(200, json={"items": runs[start : start + 2], "next_cursor": nxt})
