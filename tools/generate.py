"""
The library's generated half, from the pinned copy of the API's schema (`openapi/v1.openapi.json`):

    python tools/generate.py --pin <path to v1.openapi.json>   # take a new copy of the API's schema
    python tools/generate.py                                    # write src/zaer/_generated and src/zaer/_sync
    python tools/generate.py --check                            # fail when either differs from what it would write

`src/zaer/_generated/` is openapi-python-client's models (never edited by hand). `src/zaer/_sync/` is the blocking
client, written from the async one (`src/zaer/_async/`) by replacing its async words, so the two never drift.
`src/zaer/errors_generated.py` holds one error class per problem code, with the code's own fields.
"""

import argparse
import filecmp
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = ROOT / "openapi" / "v1.openapi.json"
PACKAGE = ROOT / "src" / "zaer"
GENERATED = PACKAGE / "_generated"
ASYNC, SYNC = PACKAGE / "_async", PACKAGE / "_sync"
ERRORS = PACKAGE / "_problems.py"
CONFIG = ROOT / "tools" / "openapi-python-client.yaml"
SYNC_WORDS = [
    (r"\basync def\b", "def"),
    (r"\bawait\s+", ""),
    (r"\basync with\b", "with"),
    (r"\basync for\b", "for"),
    (r"\bAsyncIterator\b", "Iterator"),
    (r"\bAsyncClient\b", "Client"),
    (r"\bAsyncBaseTransport\b", "BaseTransport"),
    (r"\basyncio\.sleep\b", "time.sleep"),
    (r"^import asyncio\n", ""),
    (r"\bAsyncPages\b", "Pages"),
    (r"Awaitable, ", ""),
    (r"Awaitable\[(\w+)\]", r"\1"),
    (r"\bAsyncZaer\b", "Zaer"),
    (r"\b__aenter__\b", "__enter__"),
    (r"\b__aexit__\b", "__exit__"),
    (r"\baclose\b", "close"),
    (r"\b__anext__\b", "__next__"),
    (r"\b__aiter__\b", "__iter__"),
    (r"\bStopAsyncIteration\b", "StopIteration"),
    (r"zaer\._async\b", "zaer._sync"),
]
HEADER = "# Written by tools/generate.py from src/zaer/_async/: change that, then run it.\n"


def pin(source: Path) -> None:
    """A copy of the API's schema, as the API saved it."""
    schema = json.loads(source.read_text())
    SCHEMA.write_text(json.dumps(schema, indent=1, ensure_ascii=False) + "\n")


def write(target: Path) -> None:
    """Writes the three generated parts under `target` (the package folder)."""
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "generated"
        subprocess.run(
            [
                "openapi-python-client",
                "generate",
                "--path",
                str(SCHEMA),
                "--config",
                str(CONFIG),
                "--meta",
                "none",
                "--output-path",
                str(out),
            ],
            check=True,
            capture_output=True,
        )
        shutil.rmtree(target / "_generated", ignore_errors=True)
        shutil.copytree(out, target / "_generated")
    models_only(target / "_generated")
    open_enums(target / "_generated" / "models")
    shutil.rmtree(target / "_sync", ignore_errors=True)
    (target / "_sync").mkdir(parents=True)
    for source in sorted((PACKAGE / "_async").glob("*.py")):
        text = source.read_text()
        for pattern, replacement in SYNC_WORDS:
            text = re.sub(pattern, replacement, text, flags=re.MULTILINE)
        (target / "_sync" / source.name).write_text(HEADER + text)
    (target / "_problems.py").write_text(problems())


OPEN_ENUM = """
    @classmethod
    def _missing_(cls, value: object) -> "{name}":
        # The API may add a value later (its contract allows it): an unknown one is kept as a plain value.
        member = str.__new__(cls, str(value))
        member._name_ = str(value).upper()
        member._value_ = str(value)
        return member
"""


def models_only(generated: Path) -> None:
    """Keeps the models and their types only. The generator's own client and endpoint modules import `httpx2`, which
    the library doesn't use or depend on: `zaer` makes its calls with `httpx` in `src/zaer/_async/`."""
    (generated / "client.py").unlink()
    shutil.rmtree(generated / "api")
    (generated / "__init__.py").write_text('"""The models of Zaer\'s API, generated from openapi/v1.openapi.json."""\n')


def open_enums(models: Path) -> None:
    """Every generated enum takes a value it doesn't know, instead of raising: answers may gain values."""
    for module in sorted(models.glob("*.py")):
        text = module.read_text()
        found = re.search(r"^class (\w+)\(StrEnum\):", text, flags=re.MULTILINE)
        if found:
            module.write_text(text.rstrip("\n") + "\n" + OPEN_ENUM.format(name=found.group(1)))


def problems() -> str:
    """One class per problem code: `BalanceShort` for `balance_short`, with the code's own fields typed."""
    schemas = json.loads(SCHEMA.read_text())["components"]["schemas"]
    base = set(schemas["Problem"]["properties"]) if "Problem" in schemas else set()
    base |= {"type", "title", "status", "code", "detail", "request_id"}
    types = {"integer": "int", "string": "str", "number": "float", "boolean": "bool", "array": "list[Any]"}
    lines = [
        HEADER.replace("src/zaer/_async/", "the pinned schema"),
        '"""One error class per problem code of the API."""',
        "",
    ]
    lines += ["from typing import Any", "", "from zaer.errors import ZaerError", "", ""]
    codes = []
    for code in schemas["ProblemCode"]["enum"]:
        name = "".join(part.capitalize() for part in code.split("_"))
        schema = schemas.get(f"{name}Problem", {})
        own = [field for field in schema.get("properties", {}) if field not in base]
        lines.append(f"class {name}(ZaerError):")
        lines.append(f'    """`{code}`: {schema.get("description", "").strip() or code.replace("_", " ")}"""')
        lines.append("")
        lines.append(f'    code = "{code}"')
        for field in own:
            spec = schema["properties"][field]
            kind = types.get(spec.get("type", ""), "Any")
            lines.append(f"    {field}: {kind} | None")
        lines += ["", ""]
        codes.append((code, name))
    lines.append("BY_CODE: dict[str, type[ZaerError]] = {")
    lines += [f'    "{code}": {name},' for code, name in codes]
    lines.append("}")
    return "\n".join(lines) + "\n"


def same(left: Path, right: Path) -> bool:
    if left.is_file() or right.is_file():
        return left.is_file() and right.is_file() and left.read_bytes() == right.read_bytes()
    compared = filecmp.dircmp(left, right, ignore=["__pycache__"])
    if compared.left_only or compared.right_only or compared.diff_files or compared.funny_files:
        return False
    return all(same(left / sub, right / sub) for sub in compared.common_dirs)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--pin", type=Path)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.pin:
        pin(args.pin)
    if not args.check:
        write(PACKAGE)
        return 0
    with tempfile.TemporaryDirectory() as tmp:
        fresh = Path(tmp)
        write(fresh)
        stale = [part for part in ("_generated", "_sync", "_problems.py") if not same(PACKAGE / part, fresh / part)]
    if stale:
        sys.stderr.write(f"Out of date: {', '.join(stale)}. Run python tools/generate.py.\n")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
