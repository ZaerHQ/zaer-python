import subprocess
import sys


def test_import_needs_only_the_declared_dependencies() -> None:
    # The generator's own client imports httpx2, which zaer doesn't depend on: it must never be loaded by `import zaer`.
    code = "import sys, zaer; sys.exit('httpx2' in sys.modules)"
    assert subprocess.run([sys.executable, "-c", code], check=False).returncode == 0
