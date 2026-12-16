import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_the_generated_parts_equal_what_the_pinned_schema_gives() -> None:
    done = subprocess.run(
        [sys.executable, "tools/generate.py", "--check"], check=False, capture_output=True, text=True, cwd=ROOT
    )

    assert done.returncode == 0, done.stderr
