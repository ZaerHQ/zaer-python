"""Zaer: test a website with Zaer-simulated visitors and read the report.

from zaer import Zaer
client = Zaer()                         # reads ZAER_API_KEY
run = client.runs.get("example")        # the free example
print(run.score.text)                   # 65 · 63 to 66 · Needs work
"""

from zaer import webhooks
from zaer._async.client import AsyncPages, AsyncZaer
from zaer._generated.models import IssueStatus, Map, Permission, Severity
from zaer._problems import *
from zaer._shared import VERSION as __version__
from zaer._sync.client import Pages, Zaer
from zaer.errors import ZaerConnectionError, ZaerError

__all__ = [
    "AsyncPages",
    "AsyncZaer",
    "IssueStatus",
    "Map",
    "Pages",
    "Permission",
    "Severity",
    "Zaer",
    "ZaerConnectionError",
    "ZaerError",
    "__version__",
    "webhooks",
]
