"""Errors: every API problem raises the class of its `code` (`zaer.BalanceShort`, `zaer.CapReached`, ...)."""

from typing import Any


class ZaerError(Exception):
    """An answer the API refused (`application/problem+json`): its status, code, sentence and the code's own fields."""

    code = "error"

    def __init__(self, status: int, code: str, detail: str, request_id: str | None, fields: dict[str, Any]) -> None:
        super().__init__(f"{status} {code}: {detail}")
        self.status = status
        self.code = code
        self.detail = detail
        self.request_id = request_id
        self.fields = fields
        for name, value in fields.items():
            if not hasattr(type(self), name) or name in type(self).__annotations__:
                setattr(self, name, value)


class ZaerConnectionError(Exception):
    """zaer.ai couldn't be reached, after the retries."""
