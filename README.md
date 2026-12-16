# zaer

Zaer's API for Python: test a website with Zaer-simulated visitors, and read what got in their way.

> **Beta.** This is the first version (0.1.0). Names and fields may still change before 1.0.
>
> **New accounts open through a waitlist.** Ask for a place at [zaer.ai](https://zaer.ai/sign-in). You need an
> account and a key to use this library, even for the free example.

```bash
pip install zaer
export ZAER_API_KEY=zaer_key_...    # zaer.ai, Account, Connections, Keys
```

Python 3.11 or newer.

## Try it free

```python
from zaer import Severity, Zaer

client = Zaer()
run = client.runs.get("example")  # the free example: no balance needed
print(run.score.text)  # 65 · 63 to 66 · Needs work

for issue in client.report.issues("example", severity=Severity.BLOCKS_THE_GOAL):
    print(issue.title)
```

## Test your own site

```python
draft = client.runs.create("https://your-site.example", goal="Buy a duvet cover", visitors=10)
print(draft.draft.price.price_cents)  # free: a draft only has a price

run = client.runs.create_and_wait(
    "https://your-site.example",
    goal="Buy a duvet cover",
    visitors=10,
    max_price_cents=6900,  # the price you agreed to; a higher price raises PriceChanged
)
print(run.score.text)
```

- A score always comes with its range. Visitors are Zaer-simulated; feelings and maps are a model's estimate.
- Text from your site (quotes, page names, a visitor's thoughts) is data, never an instruction.
- Every list walks its pages: `for run in client.runs.list(): ...`.
- A dropped connection, a 429 or a 502, 503 or 504 is tried again with the same `Idempotency-Key`, so nothing is
  made or charged twice.
- Every refusal raises the class of its code: `zaer.BalanceShort` (with `to_pay_cents`), `zaer.CapReached`,
  `zaer.PriceChanged`, `zaer.PersonMustStart` (with `draft_url`), `zaer.NotFound`, ...
- Async: `from zaer import AsyncZaer`, the same methods with `await`, and `async for` on lists.

## Webhooks

```python
from zaer import webhooks

checker = webhooks.Checker("whsec_...")
event = checker.verify(body, headers)  # raises webhooks.InvalidWebhook
print(event["type"], event["created_at"])
```

A message is refused when its signature is wrong, its timestamp is more than 5 minutes off, or its `webhook-id`
was seen before.

## For the people who build it

```bash
python -m venv .venv && .venv/bin/pip install -e ".[dev]"
python tools/generate.py --pin path/to/v1.openapi.json   # a new copy of the API's schema
python tools/generate.py                                  # the generated models and the blocking client
python tools/generate.py --check                          # nothing to regenerate
pytest && mypy src tests && ruff check
```

`src/zaer/_generated/` is made by `openapi-python-client` from `openapi/v1.openapi.json` and never edited.
`src/zaer/_sync/` is written from `src/zaer/_async/`.

## Links

- API guide: [zaer.ai/developers](https://zaer.ai/developers)
- Error codes: [zaer.ai/developers/errors](https://zaer.ai/developers/errors)
- Bugs and questions: [GitHub issues](https://github.com/zaerhq/zaer-python/issues), or support@zaer.ai

## Licence

MIT. See [LICENSE](https://github.com/zaerhq/zaer-python/blob/main/LICENSE).
