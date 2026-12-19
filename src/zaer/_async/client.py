"""The client, async. The blocking `Zaer` is written from this file by tools/generate.py."""

import asyncio
import time
from collections.abc import AsyncIterator, Awaitable, Callable, Mapping
from typing import Any, Generic, Self, TypeVar
from uuid import uuid4

import httpx

from zaer._generated.models import (
    Comparison,
    Content,
    Export,
    Goals,
    History,
    Issue,
    Limits,
    LiveInstallStatus,
    LiveIssue,
    LiveOverview,
    LiveSite,
    LiveSiteMade,
    Me,
    Page,
    PictureCheck,
    Prices,
    Product,
    RealVisitors,
    Run,
    Share,
    StepList,
    Technical,
    Upload,
    Visitor,
    Win,
)
from zaer._shared import (
    API,
    EXAMPLE,
    RETRIES,
    RETRY_STATUS,
    VERSION,
    WAIT_MOST,
    answer,
    api_key,
    clean,
    path_of,
    retry_after,
)
from zaer.errors import ZaerConnectionError

T = TypeVar("T")
ENDED = frozenset({"done", "stopped", "failed", "refused", "cancelled", "expired"})


class AsyncPages(Generic[T]):
    """A list that walks its pages as you go: `async for run in client.runs.list(): ...`."""

    def __init__(self, fetch: Callable[[str | None], Awaitable[Any]], parse: Callable[[Mapping[str, Any]], T]) -> None:
        self._fetch = fetch
        self._parse = parse

    def __aiter__(self) -> AsyncIterator[T]:
        return self._walk()

    async def _walk(self) -> AsyncIterator[T]:
        cursor: str | None = None
        while True:
            page = await self._fetch(cursor)
            for item in page["items"]:
                yield self._parse(item)
            cursor = page.get("next_cursor")
            if not cursor:
                return


class AsyncZaer:
    """
    Zaer's API: test a website with Zaer-simulated visitors and read the report.

    Args:
        api_key: a key from zaer.ai (Account, Connections, Keys); left out, `ZAER_API_KEY`.
        base_url: the API's address.
        transport: an httpx transport (tests use a fake one).
        timeout: seconds a call may take (a held `wait` is 50 at most).
        retries: how many times a dropped connection, a 429 or a 502, 503, 504 is tried again. A retry sends the
            same `Idempotency-Key`, so nothing is made or charged twice.
    """

    def __init__(
        self,
        api_key: str | None = None,
        base_url: str = API,
        transport: httpx.AsyncBaseTransport | None = None,
        timeout: float = 65.0,
        retries: int = RETRIES,
    ) -> None:
        # Not one of the HTTP client's own headers: those go to a picture's link too, and the key must not.
        self._authorization = f"Bearer {_key(api_key)}"
        headers = {"User-Agent": f"zaer-python/{VERSION}"}
        self._http = httpx.AsyncClient(base_url=base_url, transport=transport, timeout=timeout, headers=headers)
        self._retries = retries
        self.account = Account(self)
        self.runs = Runs(self)
        self.report = Report(self)
        self.live = Live(self)
        self.pictures = Pictures(self)

    async def request(
        self,
        method: str,
        path: str,
        params: Mapping[str, Any] | None = None,
        body: Mapping[str, Any] | None = None,
        idempotent: bool = False,
        **ids: str,
    ) -> Any:
        """One call, tried again on a dropped connection, a 429 or a 502, 503, 504, with the same key."""
        headers = {"Authorization": self._authorization}
        if idempotent:
            headers["Idempotency-Key"] = str(uuid4())
        url = path_of(path, **ids)
        for attempt in range(self._retries + 1):
            last = attempt == self._retries
            try:
                response = await self._http.request(
                    method, url, params=clean(dict(params or {})), json=body, headers=headers
                )
            except httpx.TransportError as error:
                if last:
                    raise ZaerConnectionError(f"Zaer couldn't be reached: {type(error).__name__}.") from error
                await asyncio.sleep(0.5 * 2**attempt)
                continue
            if response.status_code in RETRY_STATUS and not last:
                await asyncio.sleep(retry_after(response, attempt))
                continue
            return answer(response)
        raise AssertionError("unreachable")  # pragma: no cover

    def page(
        self, path: str, parse: Callable[[Mapping[str, Any]], T], params: Mapping[str, Any] | None = None, **ids: str
    ) -> AsyncPages[T]:
        async def fetch(cursor: str | None) -> Any:
            return await self.request("GET", path, {**(params or {}), "cursor": cursor}, None, False, **ids)

        return AsyncPages(fetch, parse)

    async def aclose(self) -> None:
        await self._http.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(self, *_: object) -> None:
        await self.aclose()


class Account:
    def __init__(self, client: AsyncZaer) -> None:
        self._c = client

    async def me(self) -> Me:
        """Who the key is: the person, the team, its permissions and cap, the balance, the parts that are on."""
        return Me.from_dict(await self._c.request("GET", "/v1/me"))

    async def prices(self) -> Prices:
        return Prices.from_dict(await self._c.request("GET", "/v1/prices"))

    async def limits(self) -> Limits:
        return Limits.from_dict(await self._c.request("GET", "/v1/limits"))

    def products(self) -> AsyncPages[Product]:
        """The team's products: runs on them can do everything; on others visitors only look."""
        return self._c.page("/v1/team/products", Product.from_dict)


class Runs:
    def __init__(self, client: AsyncZaer) -> None:
        self._c = client

    async def create(
        self,
        address: str,
        goal: str | None = None,
        visitors: int | Mapping[str, Any] | None = None,
        test_account: Mapping[str, Any] | None = None,
        coupon: str | None = None,
        keep_pictures_inside: bool = False,
    ) -> Run:
        """A draft run with its price. Free: nothing starts and nothing is spent."""
        body: dict[str, Any] = {"address": address, "keep_pictures_inside": keep_pictures_inside}
        body |= {
            k: v for k, v in {"goal": goal, "test_account": test_account, "coupon": coupon}.items() if v is not None
        }
        if visitors is not None:
            body["visitors"] = {"count": visitors} if isinstance(visitors, int) else dict(visitors)
        return Run.from_dict(await self._c.request("POST", "/v1/runs", body=body, idempotent=True))

    async def get(
        self, run_id: str, wait: int | None = None, detail: str | None = None, pictures: str | None = None
    ) -> Run:
        """A run (`"example"` for the free example). `wait` holds until something changes, 50 seconds at most."""
        params = {"wait": min(wait, WAIT_MOST) if wait else None, "detail": detail, "pictures": pictures}
        return Run.from_dict(await self._c.request("GET", "/v1/runs/{run_id}", params=params, run_id=run_id))

    def list(
        self, status: str | None = None, q: str | None = None, site: str | None = None, limit: int | None = None
    ) -> AsyncPages[Run]:
        return self._c.page("/v1/runs", Run.from_dict, {"status": status, "q": q, "site": site, "limit": limit})

    async def change(self, run_id: str, **fields: Any) -> Run:
        """A draft's goal, visitors, test_account, coupon or keep_pictures_inside. Never its address."""
        return Run.from_dict(await self._c.request("PATCH", "/v1/runs/{run_id}", body=fields, run_id=run_id))

    async def goals(self, run_id: str) -> Goals:
        """Suggested goals for a draft (once per draft; asking again gives the same)."""
        return Goals.from_dict(await self._c.request("POST", "/v1/runs/{run_id}/goals", run_id=run_id))

    async def start(self, run_id: str, max_price_cents: int) -> Run:
        """Starts a draft: this spends money. `max_price_cents` is the price the person agreed to."""
        body = {"max_price_cents": max_price_cents}
        return Run.from_dict(await self._c.request("POST", "/v1/runs/{run_id}/start", body=body, run_id=run_id))

    async def stop(self, run_id: str) -> Run:
        """Stops a run (visitors that did not run are paid back) or cancels a draft."""
        return Run.from_dict(await self._c.request("POST", "/v1/runs/{run_id}/stop", run_id=run_id))

    async def again(self, run_id: str) -> Run:
        """A new draft of a run, after a fix."""
        return Run.from_dict(await self._c.request("POST", "/v1/runs/{run_id}/again", idempotent=True, run_id=run_id))

    async def wait(self, run_id: str, timeout_s: float = 3600) -> Run:
        """Reads the run, 50 seconds at a time, until it ends."""
        ends = time.monotonic() + timeout_s
        run = await self.get(run_id)
        while str(run.state) not in ENDED and time.monotonic() < ends:
            run = await self.get(run_id, wait=WAIT_MOST)
        return run

    async def create_and_wait(
        self,
        address: str,
        goal: str,
        max_price_cents: int,
        visitors: int | Mapping[str, Any] = 10,
        timeout_s: float = 3600,
        **create: Any,
    ) -> Run:
        """Makes a draft, starts it at `max_price_cents` (raises `PriceChanged` when the price is higher, spending
        nothing) and waits until it ends."""
        draft = await self.create(address, goal=goal, visitors=visitors, **create)
        await self.start(draft.id, max_price_cents)
        return await self.wait(draft.id, timeout_s)


class Report:
    def __init__(self, client: AsyncZaer) -> None:
        self._c = client

    def issues(
        self,
        run_id: str,
        severity: str | None = None,
        group: str | None = None,
        status: str | None = None,
        page: str | None = None,
        detail: str | None = None,
    ) -> AsyncPages[Issue]:
        """What got in the way, worst first."""
        params = {"severity": severity, "group": group, "status": status, "page": page, "detail": detail}
        return self._c.page("/v1/runs/{run_id}/issues", Issue.from_dict, params, run_id=run_id)

    async def issue(self, run_id: str, issue_id: str) -> Issue:
        return Issue.from_dict(
            await self._c.request("GET", "/v1/runs/{run_id}/issues/{issue_id}", run_id=run_id, issue_id=issue_id)
        )

    async def update_issue(self, run_id: str, issue_id: str, **fields: Any) -> Issue:
        """`status`, `comment`, `check_again`, `was_this_right`."""
        data = await self._c.request(
            "PATCH", "/v1/runs/{run_id}/issues/{issue_id}", body=fields, run_id=run_id, issue_id=issue_id
        )
        return Issue.from_dict(data)

    def visitors(self, run_id: str, detail: str | None = None) -> AsyncPages[Visitor]:
        return self._c.page("/v1/runs/{run_id}/visitors", Visitor.from_dict, {"detail": detail}, run_id=run_id)

    async def visitor(self, run_id: str, visitor_id: str) -> Visitor:
        return Visitor.from_dict(
            await self._c.request(
                "GET", "/v1/runs/{run_id}/visitors/{visitor_id}", run_id=run_id, visitor_id=visitor_id
            )
        )

    async def steps(self, run_id: str, visitor_id: str, from_step: int = 1, limit: int = 20) -> StepList:
        params = {"from": from_step, "limit": limit}
        data = await self._c.request(
            "GET", "/v1/runs/{run_id}/visitors/{visitor_id}/steps", params=params, run_id=run_id, visitor_id=visitor_id
        )
        return StepList.from_dict(data)

    def pages(self, run_id: str) -> AsyncPages[Page]:
        return self._c.page("/v1/runs/{run_id}/pages", Page.from_dict, run_id=run_id)

    async def page(self, run_id: str, page_id: str, maps: list[str] | None = None) -> Page:
        data = await self._c.request(
            "GET", "/v1/runs/{run_id}/pages/{page_id}", params={"map": maps}, run_id=run_id, page_id=page_id
        )
        return Page.from_dict(data)

    def what_worked(self, run_id: str) -> AsyncPages[Win]:
        return self._c.page("/v1/runs/{run_id}/what-worked", Win.from_dict, run_id=run_id)

    async def technical(self, run_id: str, part: str | None = None) -> Technical:
        return Technical.from_dict(
            await self._c.request("GET", "/v1/runs/{run_id}/technical", params={"part": part}, run_id=run_id)
        )

    async def content(self, run_id: str, part: str | None = None) -> Content:
        return Content.from_dict(
            await self._c.request("GET", "/v1/runs/{run_id}/content", params={"part": part}, run_id=run_id)
        )

    async def history(self, run_id: str) -> History:
        return History.from_dict(await self._c.request("GET", "/v1/runs/{run_id}/history", run_id=run_id))

    async def compare(self, before: str, after: str) -> Comparison:
        """Two runs of one product, the older first; `"example"` gives the example and its earlier run."""
        if EXAMPLE in {before, after}:
            return Comparison.from_dict(await self._c.request("GET", "/v1/example/compare"))
        return Comparison.from_dict(
            await self._c.request("GET", "/v1/runs/compare", params={"before": before, "after": after})
        )

    async def export(
        self, run_id: str, format: str = "pdf", part: str | None = None, visitor_id: str | None = None
    ) -> Export:
        """A PDF, or a CSV of one part; read it again with `export_status` until `ready`."""
        body = {k: v for k, v in {"format": format, "part": part, "visitor_id": visitor_id}.items() if v is not None}
        return Export.from_dict(
            await self._c.request("POST", "/v1/runs/{run_id}/exports", body=body, idempotent=True, run_id=run_id)
        )

    async def export_status(self, run_id: str, export_id: str) -> Export:
        return Export.from_dict(
            await self._c.request("GET", "/v1/runs/{run_id}/exports/{export_id}", run_id=run_id, export_id=export_id)
        )

    async def share(self, run_id: str, audience: str, expiry: str | None = None, locale: str | None = None) -> Share:
        """The report's share link and who may open it. People are invited on zaer.ai, never here."""
        body = {k: v for k, v in {"audience": audience, "expiry": expiry, "locale": locale}.items() if v is not None}
        return Share.from_dict(await self._c.request("PUT", "/v1/runs/{run_id}/share", body=body, run_id=run_id))

    async def unshare(self, run_id: str) -> None:
        await self._c.request("DELETE", "/v1/runs/{run_id}/share", run_id=run_id)


class Live:
    def __init__(self, client: AsyncZaer) -> None:
        self._c = client

    def sites(self) -> AsyncPages[LiveSite]:
        return self._c.page("/v1/live/sites", LiveSite.from_dict)

    async def site(self, site_id: str) -> LiveSite:
        return LiveSite.from_dict(await self._c.request("GET", "/v1/live/sites/{site_id}", site_id=site_id))

    async def overview(self, site_id: str, **filters: Any) -> LiveOverview:
        """A site now and this period (`from`, `to`, `device`, `environment`); `"example"` reads the example."""
        return LiveOverview.from_dict(
            await self._c.request("GET", "/v1/live/sites/{site_id}/overview", params=filters, site_id=site_id)
        )

    def issues(self, site_id: str, **filters: Any) -> AsyncPages[LiveIssue]:
        return self._c.page("/v1/live/sites/{site_id}/issues", LiveIssue.from_dict, filters, site_id=site_id)

    async def issue(self, site_id: str, issue_id: str) -> LiveIssue:
        return LiveIssue.from_dict(
            await self._c.request(
                "GET", "/v1/live/sites/{site_id}/issues/{issue_id}", site_id=site_id, issue_id=issue_id
            )
        )

    async def connect(self, address: str, name: str | None = None) -> LiveSiteMade:
        body = {"address": address, **({"name": name} if name else {})}
        return LiveSiteMade.from_dict(await self._c.request("POST", "/v1/live/sites", body=body, idempotent=True))

    async def install_status(self, site_id: str) -> LiveInstallStatus:
        return LiveInstallStatus.from_dict(
            await self._c.request("GET", "/v1/live/sites/{site_id}/install-status", site_id=site_id)
        )

    async def mark_fixed(self, site_id: str, issue_id: str, undo: bool = False) -> LiveIssue:
        method = "DELETE" if undo else "POST"
        data = await self._c.request(
            method, "/v1/live/sites/{site_id}/issues/{issue_id}/fixed", site_id=site_id, issue_id=issue_id
        )
        return LiveIssue.from_dict(data)

    async def real_visitors(self, run_id: str, issue_id: str, site_id: str) -> RealVisitors:
        """Did real visitors hit a run's issue? A match is a best guess: open both to be sure."""
        data = await self._c.request(
            "POST",
            "/v1/runs/{run_id}/issues/{issue_id}/real-visitors",
            body={"site_id": site_id},
            run_id=run_id,
            issue_id=issue_id,
        )
        return RealVisitors.from_dict(data)


class Pictures:
    def __init__(self, client: AsyncZaer) -> None:
        self._c = client

    async def upload(self, file_name: str, type: str) -> Upload:
        """A place to send one picture (PNG, JPEG, WebP): then `send` it, and read `upload_status` until `ready`."""
        body = {"file_name": file_name, "type": type}
        return Upload.from_dict(await self._c.request("POST", "/v1/uploads", body=body, idempotent=True))

    async def send(self, upload: Upload, content: bytes) -> None:
        """One PUT of the file to the upload's address, with its headers. Your key is never sent there."""
        headers = dict(upload.put_headers.to_dict()) if hasattr(upload.put_headers, "to_dict") else {}
        response = await self._c._http.put(str(upload.put_url), content=content, headers=headers)
        response.raise_for_status()

    async def upload_status(self, upload_id: str) -> Upload:
        return Upload.from_dict(await self._c.request("GET", "/v1/uploads/{upload_id}", upload_id=upload_id))

    async def check(
        self,
        picture: Mapping[str, str],
        goal: str | None = None,
        maps: list[str] | None = None,
        max_price_cents: int | None = None,
    ) -> PictureCheck:
        """Checks one picture (`{"upload_id": ...}` or `{"url": ...}`). It may spend money: pass the agreed price."""
        body: dict[str, Any] = {"picture": dict(picture)}
        body |= {
            k: v for k, v in {"goal": goal, "maps": maps, "max_price_cents": max_price_cents}.items() if v is not None
        }
        return PictureCheck.from_dict(await self._c.request("POST", "/v1/pictures/checks", body=body, idempotent=True))

    async def check_status(self, check_id: str) -> PictureCheck:
        return PictureCheck.from_dict(await self._c.request("GET", "/v1/pictures/checks/{check_id}", check_id=check_id))

    async def design(
        self,
        name: str,
        screens: list[Mapping[str, Any]],
        goal: str,
        max_price_cents: int,
        links: list[Mapping[str, Any]] | None = None,
        visitors: int | None = None,
    ) -> Run:
        """Tests a design before it is built: screens as uploads or picture addresses, and the links between them."""
        body: dict[str, Any] = {
            "name": name,
            "screens": [dict(s) for s in screens],
            "goal": goal,
            "max_price_cents": max_price_cents,
        }
        body["links"] = [dict(link) for link in links or []]
        if visitors:
            body["visitors"] = {"count": visitors}
        return Run.from_dict(await self._c.request("POST", "/v1/design-checks", body=body, idempotent=True))


def _key(given: str | None) -> str:
    return api_key(given)
