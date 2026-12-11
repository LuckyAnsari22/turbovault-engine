"""The CLI must not crash when stdout uses a legacy, non-UTF-8 encoding."""

import os
import subprocess
import sys
from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parent.parent


def test_print_success_survives_legacy_stdout_encoding() -> None:
    """Regression: '✓' raised UnicodeEncodeError under cp1252 (Windows, redirected output)."""
    env = {**os.environ, "PYTHONIOENCODING": "cp1252", "PYTHONPATH": str(BACKEND_DIR)}
    result = subprocess.run(
        [
            sys.executable,
            "-c",
            "from engine.cli.utils.console import print_success; print_success('done')",
        ],
        capture_output=True,
        env=env,
        cwd=BACKEND_DIR,
        timeout=60,
    )
    assert result.returncode == 0, result.stderr.decode("utf-8", "replace")
    assert b"done" in result.stdout
